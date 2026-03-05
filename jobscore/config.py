import os
from pathlib import Path
from dotenv import load_dotenv

# ── Paths ──────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).parent
ENV_FILE = BASE_DIR / ".env"
OUTPUTS_DIR = BASE_DIR / "outputs"
PROMPTS_DIR = BASE_DIR / "prompts"

# ── Groq Model ──────────────────────────────────────────────────────────────
MODEL = "llama-3.3-70b-versatile"
MAX_TOKENS = 2000

# ── Company Profile — CodeCraft Studio ─────────────────────────────────────
COMPANY_PROFILE = {
    "name": "CodeCraft Studio",
    "location": "Lahore, Pakistan",
    "team_size": 12,
    "years_active": 6,
    "specialties": [
        "full-stack web applications",
        "mobile app development",
        "API design and integration",
        "SaaS platforms",
        "ecommerce solutions",
    ],
    "tagline": "We build clean, scalable software for US and EU clients.",
    "past_projects": [
        "Built a multi-tenant SaaS dashboard for a US logistics startup (Django + React)",
        "Delivered a React Native fitness app with real-time sync for a UK health brand",
        "Migrated a legacy PHP monolith to FastAPI microservices for a Dutch fintech",
        "Developed a Shopify custom app with inventory automation for a US ecommerce brand",
    ],
}

# ── Hardcoded Skill Set ─────────────────────────────────────────────────────
SKILL_SET = {
    "Mobile": ["React Native", "Flutter", "Kotlin"],
    "Backend": ["Node.js", "Django", "FastAPI"],
    "Frontend": ["React", "Next.js", "Vue"],
    "Databases": ["PostgreSQL", "MySQL", "MongoDB"],
    "DevOps / Cloud": ["AWS", "Docker", "GCP"],
    "CMS / Ecommerce": ["Shopify", "WordPress", "WooCommerce"],
    "APIs": ["REST", "GraphQL", "WebSockets"],
}

# Flat list for prompt injection
ALL_SKILLS = [skill for skills in SKILL_SET.values() for skill in skills]


# ── API Key Loader ──────────────────────────────────────────────────────────
def load_api_key() -> str:
    """Load Groq API key from .env, or prompt user to enter it once and save it."""
    load_dotenv(ENV_FILE)
    key = os.getenv("GROQ_API_KEY")

    if key:
        return key

    print("\n[setup] No GROQ_API_KEY found.")
    print("Get your free key at: https://console.groq.com\n")
    key = input("Paste your Groq API key here: ").strip()

    if not key:
        raise ValueError("API key cannot be empty.")

    # Save to .env for all future runs
    with open(ENV_FILE, "w") as f:
        f.write(f"GROQ_API_KEY={key}\n")

    print(f"[setup] Key saved to {ENV_FILE}. You won't be asked again.\n")
    return key