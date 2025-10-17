# src/utils/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    COMPOSIO_API_KEY = os.getenv("COMPOSIO_API_KEY")
    
    # Model Settings
    GROQ_MODEL = "llama-3.1-8b-instant"
    
    # Content Settings
    SLACK_CHANNEL = "general"  # Change to your channel
    GOOGLE_DOCS_FOLDER = "YouTube Analysis"  # Folder name in Google Drive
    
    # Workflow Settings
    ENABLE_GOOGLE_DOCS = True
    ENABLE_SLACK = True  
    ENABLE_GOOGLE_SHEETS = True
    ENABLE_EMAIL = False  # Optional
    
    # Output Settings
    SAVE_RESULTS = True
    CREATE_DEMO_VIDEO = True