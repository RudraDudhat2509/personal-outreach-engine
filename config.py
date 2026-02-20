# =============================================================
# config.py — Rudra's Job Pipeline Configuration
# =============================================================

import os

# --- YOUR PROFILE (used for embedding similarity) ---
PROFILE = """
Name: Rudra Dudhat
Education: IIT Bhilai, B.Tech Data Science & AI, CGPA 9.48
Skills: Python, ML (LightGBM, CatBoost, PyTorch, Scikit-learn), 
        LLM/GenAI (LangChain, OpenAI API, RAG, HuggingFace),
        MLOps (Docker, AWS EC2, GitHub Actions, Firebase),
        Web (Streamlit, Flask, Gradio)
Projects: 
  - OptiQuant: Ensemble ML trading app, deployed on AWS, Sharpe 1.05
  - Cascade AI: Multi-agent LLM platform on Firebase with parallel pipelines
Interests: AI/ML engineering, LLM systems, quantitative finance, agent frameworks
"""

# --- TARGET JOB CRITERIA ---
TARGET_ROLES = [
    "ML Engineer Intern",
    "AI Engineer Intern", 
    "Data Science Intern",
    "LLM Engineer Intern",
    "Software Engineer Intern AI/ML",
    "GenAI Intern",
    "NLP Engineer Intern",
]

TARGET_KEYWORDS = [
    "machine learning", "LLM", "generative AI", "deep learning",
    "NLP", "computer vision", "MLOps", "AI research", "data science",
    "quantitative", "python", "PyTorch", "transformer"
]

# --- PREFERENCES (heuristic scoring weights) ---
PREFERENCES = {
    # Location
    "HARD_LOCATION_FILTER": ["remote", "navi mumbai", "mumbai", "work from home", "wfh"],
    
    # Stipend range (INR/month)
    "min_stipend": 5000,
    "max_stipend": 50000,  # anything above this is a bonus
    
    # Company stage (higher = better fit)
    "company_stage_scores": {
        "series_a": 10,
        "series_b": 9,
        "seed": 8,
        "pre_seed": 7,
        "series_c": 6,
        "bootstrapped": 6,
        "series_d": 4,
        "public": 3,
        "unknown": 5,
    },
    
    # Company type
    "company_type_scores": {
        "ai_startup": 10,
        "fintech": 9,
        "deeptech": 9,
        "saas": 7,
        "edtech": 6,
        "ecommerce": 4,
        "it_services": 2,
        "unknown": 5,
    },
    
    # Good signals in job description
    "green_flags": [
        "mentorship", "mentor", "learning", "research", "publications",
        "flexible", "async", "ownership", "impact", "small team",
        "founding team", "equity", "ppo", "pre-placement offer"
    ],
    
    # Bad signals
    "red_flags": [
        "unpaid", "no stipend", "rotational", "excel", "powerpoint",
        "data entry", "cold calling", "sales intern", "marketing intern"
    ]
}


from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GOOGLE_SHEETS_CREDS_FILE = "credentials.json"  # OAuth2 creds for Sheets
SPREADSHEET_NAME = "Rudra Job Pipeline"

JOBS_PER_SOURCE = 20       # how many jobs to scrape per platform
SIMILARITY_THRESHOLD = 0.4  # minimum cosine similarity to include a job
TOP_N_JOBS = 50             # final jobs to add to sheet
