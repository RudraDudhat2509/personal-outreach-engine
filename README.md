# 🎯 Rudra's Job Outreach Pipeline

Automated job scraping → scoring → email generation → reply tracking → classifier.

---

## Setup (One Time)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI key
Create a `.env` file:
```
OPENAI_API_KEY=sk-...
```

### 3. Set up Google Sheets API
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project → Enable **Google Sheets API** and **Google Drive API**
3. Create a **Service Account** → Download JSON key → save as `credentials.json` in this folder
4. Share your Google Sheet with the service account email (it looks like `xxx@xxx.iam.gserviceaccount.com`)

### 4. Run setup
```bash
python main.py setup
```

---

## Daily Workflow

```
python main.py scrape     # Monday — find new jobs
                          # Open Sheet, fill Hiring Manager Email via Lusha
python main.py emails     # Generate cold emails
python main.py review     # Approve/edit emails
python main.py send       # Copy-paste and send, mark as sent
python main.py track      # Daily — mark any replies received
```

---

## How Lusha Works (Step 3)
1. Open the Google Sheet
2. For each job you want to email, go to the company's LinkedIn
3. Use the Lusha Chrome extension to find the hiring manager's email
4. Paste it into the **Hiring Manager Email** column
5. Run `python main.py emails`

---

## The Email Strategy
Emails ask for a **small task/project** instead of an interview.  
e.g. *"I'd love to spend a weekend building X for you as a trial"*

This works because:
- It signals confidence (you're not begging, you're proposing)  
- It filters for companies with good mentorship culture
- It's memorable — 1 in 50 cold emails does this

---

## The Classifier (Step 7)
After you get ~10+ labeled replies (positive/negative), the system trains a  
logistic regression classifier on your email features. It then **re-ranks future  
jobs** based on predicted reply probability — getting smarter with each batch.
