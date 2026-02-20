# =============================================================
# email/email_generator.py — LLM-powered cold email generator
# =============================================================

from openai import OpenAI
from config import OPENAI_API_KEY, PROFILE

client = OpenAI(api_key=OPENAI_API_KEY)

RUDRA_BIO = """
Name: Rudra Dudhat
College: IIT Bhilai — B.Tech Data Science & AI (Sem 4), CGPA: 9.48/10
Projects:
  1. OptiQuant — Built a full-stack ML trading app (LightGBM + CatBoost + RF ensemble).
     Deployed on AWS EC2 via Docker + CI/CD. Achieved Sharpe 1.05, CAGR 28.16%.
     Has SHAP explainability layer. Real metrics, not toy project.
  2. Cascade AI — Multi-agent LLM platform on Firebase. LLM planner decomposes
     tasks into specialized agents (search, scrape, audit, format) running in parallel
     via Cloud Functions. Self-healing router with conditional branching. 
     GCS for intermediate data. Redis session state.
Skills: Python, PyTorch, LightGBM, CatBoost, LangChain, OpenAI API, RAG, Docker, AWS, Firebase
Interests: AI/ML systems, LLM agents, quantitative finance
Looking for: Internship with good mentorship, meaningful work, remote/Mumbai preferred
Email: contact.rdudhat@gmail.com
GitHub: github.com/RudraDudhat2509
LinkedIn: linkedin.com/in/rdudhat-iitbhilai
"""


def research_company(company: str, role: str, job_description: str) -> str:
    """Uses LLM to research company and extract relevant talking points."""
    
    prompt = f"""You are helping craft a cold outreach email. Research the following company and role.

Company: {company}
Role: {role}
Job Description: {job_description}

Based on what you know about this company, provide:
1. What the company does (1-2 sentences, specific)
2. Their core technical challenge or product focus
3. How an ML/AI intern could contribute meaningfully
4. Any recent notable work, product, or achievement worth mentioning
5. The tone/culture (serious research, fast-paced startup, etc.)

Keep it factual and specific. If you don't know something, say "Unknown" rather than guessing.
Format as JSON: {{"what_they_do": "", "core_challenge": "", "intern_contribution": "", "notable_work": "", "culture": ""}}"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f'{{"what_they_do": "{company}", "core_challenge": "Unknown", "intern_contribution": "ML/AI work", "notable_work": "Unknown", "culture": "Unknown"}}'


def generate_email(job: dict) -> dict:
    """
    Generates a deeply researched cold email for a job.
    Strategy: Ask for a TASK/PROJECT instead of standard interview.
    This filters for companies that value work over credentials.
    """
    
    company = job.get("company", "")
    role = job.get("title", "")
    description = job.get("description", "")
    hiring_manager = job.get("Hiring Manager Name", "")
    
    # Step 1: Research the company
    print(f"  🔍 Researching {company}...")
    company_research = research_company(company, role, description)
    
    # Step 2: Generate the email
    prompt = f"""You are helping Rudra Dudhat write a cold outreach email for an internship.

RUDRA'S PROFILE:
{RUDRA_BIO}

TARGET COMPANY RESEARCH:
{company_research}

JOB: {role} at {company}
HIRING MANAGER: {hiring_manager if hiring_manager else "Hiring Team"}

STRICT EMAIL RULES:
1. DO NOT write a generic "I am a passionate student" email
2. DO reference something SPECIFIC about the company's work
3. DO NOT ask for an interview — instead, propose a SMALL TASK or project
   (e.g., "I'd love to spend a weekend building X for you as a trial")
   This signals confidence and filters for good mentors
4. Keep it under 200 words — busy people don't read long emails
5. Subject line must be specific and intriguing, not generic
6. Lead with VALUE, not credentials
7. Mention ONE specific project of Rudra's that's directly relevant to their work
8. End with a specific, low-friction ask

TONE: Confident, direct, curious. NOT desperate or sycophantic.

Return JSON: {{"subject": "...", "body": "..."}}

The body should be plain text (no HTML), professional but human."""

    try:
        response = client.chat.completions.create(
            model="gpt-4o",  # Use 4o for email quality — worth the cost
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.7,
        )
        
        import json
        result = json.loads(response.choices[0].message.content)
        
        return {
            "subject": result.get("subject", ""),
            "body": result.get("body", ""),
            "company_research": company_research,
            "success": True
        }
    
    except Exception as e:
        print(f"  ⚠️ Email generation failed for {company}: {e}")
        return {"subject": "", "body": "", "success": False, "error": str(e)}


def generate_emails_for_pending_jobs(pending_jobs: list) -> list:
    """Generates emails for all pending jobs that have hiring manager info."""
    
    print(f"\n✉️ Generating emails for {len(pending_jobs)} jobs...")
    results = []
    
    for job in pending_jobs:
        print(f"\n  → {job.get('Title', '')} at {job.get('Company', '')}")
        
        email = generate_email({
            "company": job.get("Company", ""),
            "title": job.get("Title", ""),
            "description": job.get("Notes", "") or job.get("Title", ""),
            "Hiring Manager Name": job.get("Hiring Manager Name", ""),
        })
        
        results.append({
            "row_index": job.get("row_index"),
            "company": job.get("Company"),
            "email": email,
        })
    
    return results
