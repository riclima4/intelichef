"""
Shared configuration for ingestion scripts.
"""

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:changeme@localhost:5432/intellichef")
ELASTICSEARCH_URL = os.getenv("ELASTICSEARCH_URL", "http://localhost:9200")
RECIPE_API_KEY = os.getenv("RECIPE_API_KEY", "")
RECIPE_API_BASE_URL = os.getenv("RECIPE_API_BASE_URL", "")
BATCH_SIZE = int(os.getenv("BATCH_SIZE", "100"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
