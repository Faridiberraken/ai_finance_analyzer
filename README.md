# =========================
# README.md
# =========================
# AI Finance Analyzer (Revolut)
An AI-powered personal finance analyzer that extracts insights from Revolut CSV statements using an open-source LLM via API.
# Features
📊 Parses Revolut transaction data
🧠 Automatically categorizes spending
📈 Generates financial summaries
🤖 AI-powered insights:
Spending patterns
Waste detection
Savings suggestions
Anomaly detection
⚡ No local model setup (API-only)
# Tech Stack
Python
Pandas
OpenRouter API
Open-source LLM:
arcee-ai/trinity-large-thinking:free
python-dotenv
# Project Structure
.
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
# Setup
1. Clone the repo
git clone https://github.com/your-username/ai-finance-analyzer.git
cd ai-finance-analyzer
2. Install dependencies
pip install -r requirements.txt
3. Create .env
touch .env
Add your API key:
OPENROUTER_API_KEY=sk-xxxx
4. Run the analyzer
python main.py your_revolut_file.csv
📥 Input Format
Export your transactions from Revolut as CSV.
Expected columns:
Date
Description
Amount
📤 Output
Summary
{
  "total_spent": -1200,
  "total_income": 2500,
  "top_categories": {
    "food": -400,
    "transport": -200
  },
  "monthly_trend": {
    "2024-01": 500,
    "2024-02": -300
  }
}
AI Insights
Example:
- You spend heavily on food delivery
- Transport costs are consistent
- Consider reducing subscription services
- Unusual spike in spending mid-month
# Environment Variables
Variable	Description
OPENROUTER_API_KEY	API key for OpenRouter
⚠️ Notes
Uses OpenRouter free-tier models
Model availability may vary
Current working model:
arcee-ai/trinity-large-thinking:free
# How It Works
Load CSV
Categorize transactions using keyword rules
Aggregate financial data
Send structured summary to LLM
Generate human-readable insights
# Future Improvements
 Better categorization (ML-based)
 Streamlit dashboard
 JSON structured AI output
 Spending score (0–100)
 Multi-bank support
 Real-time API ingestion
# Contributing
PRs welcome. For major changes, open an issue first.
# License
MIT License
# Why This Project?
This project demonstrates how to:
Combine data analysis + LLMs
Build AI-powered fintech tools
Use open-source models without local setup
