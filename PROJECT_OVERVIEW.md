# 🍳 IntelliChef: GPT-based RAG Platform for Culinary Contexts

## 📝 Project Overview

This project is an academic implementation of a **GPT-powered platform** utilizing **RAG (Retrieval-Augmented Generation)** to provide context-aware culinary assistance. It satisfies the requirement of creating a "platform of GPTs with RAG applied to specific contexts using both structured and unstructured data."

### 🎯 Objective
To build a specialized AI assistant (IntelliChef) that helps users with recipe recommendations, meal planning, and culinary questions by grounding AI responses in a curated knowledge base of structured recipe data and unstructured culinary literature.

---

## 🏗️ Technical Architecture

The platform follows a modern microservices-inspired architecture:

### 1. Data Ingestion Layer (`/ingestion`)
Handles the processing and indexing of diverse data sources:
- **Unstructured Data**: Extracts text from PDF cookbooks (`cookbook.pdf`) using PyMuPDF and chunks it using LangChain's `RecursiveCharacterTextSplitter`.
- **Structured Data**: Fetches recipe metadata from external APIs and synchronizes record details into a PostgreSQL database.
- **Vectorization**: Uses `SentenceTransformer` (all-MiniLM-L6-v2) to convert text chunks into high-dimensional embeddings.

### 2. Knowledge Base (Retrieval Layer)
- **Vector Database**: **Qdrant** is used to store embeddings and perform semantic similarity searches. This allows the system to find relevant recipes even when keywords don't match exactly.
- **Relational Database**: **PostgreSQL** (via Supabase) stores structured information such as user preferences, meal plans, and normalized recipe attributes.

### 3. Backend Orchestrator (`/backend`)
A **FastAPI** application that manages the RAG lifecycle:
- **Search Service**: Interfaces with Qdrant to retrieve the top-K relevant context chunks for any user query.
- **LLM Service**: Connects to advanced Language Models (via Groq/Mistral) to generate responses.
- **Contextual Augmentation**: Injects the retrieved context into a custom system prompt, ensuring the AI "knows" specific recipes before responding.

### 4. Frontend Interface (`/frontend`)
An **Angular 19** web application providing:
- **Interactive Chat**: A real-time interface for querying the AI.
- **Structured Displays**: Visual components to render recipes, ingredient lists, and cooking instructions fetched from the AI's structured output.
- **Responsive Design**: Modern UI with a focus on usability in a kitchen environment.

---

## 🔄 The RAG Workflow

1.  **Ingestion**: Culinary PDFs and API data are processed and stored in Qdrant.
2.  **Query**: The user asks, *"How do I make a low-carb chicken dinner?"*
3.  **Retrieval**: The system searches Qdrant for "low-carb chicken" and retrieves specific text blocks from indexed cookbooks.
4.  **Augmentation**: The prompt becomes: *"Using the following context: [Retrieved Chunks], answer the user's question: [User Query]"*.
5.  **Generation**: The GPT model generates a structured recipe response based on the provided context.

---

## 🎓 Academic Requirements Alignment

| Requirement | Implementation in IntelliChef |
| :--- | :--- |
| **Plataforma de GPTs** | Custom AI assistant focused on culinary context with specialized system prompts. |
| **RAG (Retrieval-Augmented Generation)** | Full pipeline from vectorization to semantic retrieval and prompt injection. |
| **Contextos Específicos** | Exclusively focused on Gastronomy and Meal Planning. |
| **Dados Não Estruturados** | PDF parsing and processing of raw cookbook text. |
| **Dados Estruturados** | PostgreSQL integration and API-driven recipe metadata. |

---

## 🚀 Future Roadmap
- **Multi-modal Support**: Image-to-recipe generation.
- **Voice Integration**: Hands-free cooking assistance.
- **Personalized RAG**: Weighting search results based on user dietary restrictions stored in the database.
