import pandas as pd
import requests
import os
from dotenv import load_dotenv


# -----------------------------
# LOAD ENV VARIABLES
# -----------------------------

load_dotenv()  # loads variables from .env file

# -----------------------------
# 1. LOAD DATA
# -----------------------------
def load_revolut_csv(path):
    df = pd.read_csv(path)
    df = df[df["State"] == "COMPLETED"]
    
    df = df.rename(columns={"Started Date":"date",
                       "Description":"description",
                       "Amount":"amount",
                       "Currency":"currency"
                       })
    df["description"] = df["description"].astype(str)
    df["amount"] = df["amount"].astype(float)
    df["date"] = pd.to_datetime(df["date"])
    df.drop(["Type","Product","Completed Date","Fee", "State","Balance"], axis = 1)
    return df

# -----------------------------
# 2. CATEGORIZATION
# -----------------------------
CATEGORIES = {
    "food": ["restaurant", "cafe", "uber eats", "food"],
    "transport": ["uber", "grab", "taxi", "bus"],
    "shopping": ["amazon", "zara", "store"],
    "entertainment": ["netflix", "spotify", "cinema"],
}

def categorize(desc):
    desc = desc.lower()
    for cat, keywords in CATEGORIES.items():
        if any(k in desc for k in keywords):
            return cat
    return "other"

def apply_categorization(df):
    df["category"] = df["description"].apply(categorize)
    return df


# -----------------------------
# 3. FEATURE ENGINEERING
# -----------------------------

def build_summary(df):
    expenses = df[df["amount"]<0]
    income = df[df["amount"]>0]

    summary={
        "total_spent":float(expenses["amount"].sum()),
        "total_income":float(income["amount"].sum()),
        "top_categories": expenses.groupby("category")["amount"].sum().to_dict(),
        "monthly_trend":df.groupby(df["date"].dt.to_period("M"))["amount"].sum().astype(float).to_dict()
    }
    return summary

# -----------------------------
# 4. LLM INTEGRATION (OpenRouter ONLY)
# -----------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_insights(summary):
    if not OPENROUTER_API_KEY:
        return "❌ Missing OPENROUTER_API_KEY. Set it before running."

    prompt = f"""
You are a financial analyst.

Here is a user's transaction summary:       
{summary}



Tasks:
1. Identify spending patterns
2. Highlight unnecessary expenses
3. Suggest 3 ways to save money
4. Detect anomalies

Be concise and actionable.
"""
    
    response = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "arcee-ai/trinity-large-thinking:free",
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            },
            timeout=30
        )
    data = response.json()
    
    print(response.status_code)
    print(response.text)
    
    return data.get("choices", [{}])[0].get("message", {}).get("content", "No response")


# -----------------------------
# 5. MAIN PIPELINE
# -----------------------------

def run_pipeline(csv_path):
    df = load_revolut_csv(csv_path)
    df = apply_categorization(df)
    summary = build_summary(df)
    insights = generate_insights(summary)

    return {
        "summary": summary,
        "insights": insights
    }

# -----------------------------
# 6. CLI ENTRY
# -----------------------------

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python main.py <revolut_csv>")
        exit(1)
    result = run_pipeline(sys.argv[1])

    print("\n === SUMMARY ===")
    print(result["summary"])
    print("\n === INSIGHTS ===")
    print(result["insights"])