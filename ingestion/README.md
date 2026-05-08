# IntelliChef Ingestion

Python scripts for data ingestion, transformation, and indexing.

## Structure

```
ingestion/
├── scripts/           # Executable pipeline scripts
│   └── run_pipeline.py
├── src/
│   ├── extractors/    # Data source extractors
│   ├── transformers/  # Data transformation logic
│   ├── loaders/       # Database & search index loaders
│   └── config.py      # Shared configuration
├── tests/             # Test suite
├── requirements.txt   # Python dependencies
└── .env.example       # Environment variables template
```

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows
pip install -r requirements.txt
python scripts/run_pipeline.py
```
