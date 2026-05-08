"""
IntelliChef — Main Ingestion Pipeline Runner
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.pipeline import IngestionPipeline

def main():
    """Run the full ingestion pipeline."""
    print("🍳 IntelliChef Ingestion Pipeline")
    print("=" * 40)

    try:
        pipeline = IngestionPipeline()
        pipeline.run()
    except Exception as e:
        print(f"❌ Pipeline failed: {str(e)}")
        sys.exit(1)

    print("=" * 40)


if __name__ == "__main__":
    main()
