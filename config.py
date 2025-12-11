"""
Configuration for Domain Reputation System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Groq API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "mixtral-8x7b-32768"  # Will fallback to available model if decommissioned
# Supported models: mixtral-8x7b-32768, llama2-70b-4096, gemma-7b-it, llama3-8b-8192

# Domain Reputation Configuration
MIN_REPUTATION_SCORE = 0.0
MAX_REPUTATION_SCORE = 100.0
SAFE_DOMAIN_THRESHOLD = 60.0  # Domains with score >= 60 are considered safe
SUSPICIOUS_DOMAIN_THRESHOLD = 30.0  # Domains with score < 30 are considered suspicious

# Cache configuration
ENABLE_CACHE = True
CACHE_EXPIRY_HOURS = 24

# Logging configuration
LOG_LEVEL = "INFO"
