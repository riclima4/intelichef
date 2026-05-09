import fitz  # PyMuPDF
import os
from pathlib import Path
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http import models
from dotenv import load_dotenv

from src.loaders.db_loader import DBLoader
from src.transformers.recipe_cleaner import RecipeCleaner

load_dotenv()

class IngestionPipeline:
    def __init__(self):
        # ... (keep existing init logic)
        self.qdrant_url = os.getenv("QDRANT_URL", "http://localhost:6333")
        self.qdrant_api_key = os.getenv("QDRANT_API_KEY")
        self.collection_name = os.getenv("QDRANT_COLLECTION_NAME", "recipes")
        self.database_url = os.getenv("DATABASE_URL")
        self.model_name = os.getenv("EMBEDDING_MODEL_NAME", "all-MiniLM-L6-v2")
        self.input_dir = Path(os.getenv("PDF_INPUT_DIR", "./data/recipes"))
        
        # Initialize clients
        self.model = SentenceTransformer(self.model_name)
        self.qdrant = QdrantClient(url=self.qdrant_url, api_key=self.qdrant_api_key)
        self.db_loader = DBLoader(self.database_url) if self.database_url else None
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1500,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def clean_text(self, text: str) -> str:
        """Clean up common PDF noise and footers."""
        import re
        text = re.sub(r'\d+\s+\+\s+MASTER RECIPES', '', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()

    def extract_text_from_pdf(self, pdf_path: Path) -> str:
        """Step 1 & 2: Load PDF and extract text using PyMuPDF (fitz)."""
        text = ""
        try:
            doc = fitz.open(str(pdf_path))
            for page in doc:
                text += page.get_text("text") + "\n"
            doc.close()
        except Exception as e:
            print(f"Error reading PDF {pdf_path.name} with PyMuPDF: {e}")
        return text

    def split_into_chunks(self, text: str) -> List[str]:
        """Step 3: Split text into manageable recipe chunks."""
        return self.text_splitter.split_text(text)

    def ensure_collection(self, vector_size: int, recreate: bool = True):
        """Ensure the Qdrant collection exists."""
        collections = self.qdrant.get_collections().collections
        exists = any(c.name == self.collection_name for c in collections)
        
        if exists and recreate:
            print(f"Recreating collection: {self.collection_name}")
            self.qdrant.delete_collection(self.collection_name)
            exists = False

        if not exists:
            print(f"Creating Qdrant collection: {self.collection_name}")
            self.qdrant.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=vector_size,
                    distance=models.Distance.COSINE
                )
            )

    async def run(self):
        """Run the full ingestion pipeline."""
        if not self.input_dir.exists():
            print(f"Input directory {self.input_dir} not found. Creating it...")
            self.input_dir.mkdir(parents=True, exist_ok=True)
            return

        pdf_files = list(self.input_dir.glob("*.pdf"))
        if not pdf_files:
            print("No PDF files found in the input directory.")
            return

        print(f"Found {len(pdf_files)} PDF files. Starting ingestion...")

        all_chunks = []
        metadata = []

        for pdf_path in pdf_files:
            print(f"Processing {pdf_path.name}...")
            text = self.extract_text_from_pdf(pdf_path)
            text = self.clean_text(text) 
            chunks = self.split_into_chunks(text)
            
            all_chunks.extend(chunks)
            for chunk in chunks:
                chunk_metadata = {
                    "source": pdf_path.name, 
                    "text": chunk,
                    "preview": chunk[:100].replace("\n", " ") + "..." 
                }
                metadata.append(chunk_metadata)
                
                # Optional: Load cleaned recipe data into SQL DB if DBLoader is available
                if self.db_loader:
                    # Basic extraction for DB (first line as title)
                    title = chunk.split('\n')[0][:100]
                    await self.db_loader.load({
                        "title": title,
                        "description": f"Extracted from {pdf_path.name}",
                        "instructions": chunk,
                        "cooking_time": "N/A",
                        "servings": 4
                    })

        if not all_chunks:
            print("No text extracted from PDFs.")
            return

        print(f"Generating embeddings for {len(all_chunks)} chunks...")
        embeddings = self.model.encode(all_chunks)

        self.ensure_collection(vector_size=len(embeddings[0]))

        print(f"Storing {len(all_chunks)} vectors in Qdrant...")
        self.qdrant.upload_collection(
            collection_name=self.collection_name,
            vectors=embeddings,
            payload=metadata,
            ids=None 
        )

        print("✅ Ingestion complete.")
