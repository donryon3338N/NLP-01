import pandas as pd
from financial_summarizer import FinancialSummarizer

def generate_daily_briefing(csv_path="mock_financial_news.csv"):
    df = pd.read_csv(csv_path)
    summarizer = FinancialSummarizer()
    
    print("\n" + "="*50)
    print(" FINANCIAL NEWS DAILY BRIEFING ")
    print("="*50 + "\n")
    
    import json
    briefings = []
    for index, row in df.iterrows():
        print(f"Processing Article {row['id']}: {row['title']}")
        
        # Use abstractive if available, otherwise fallback to extractive
        if summarizer.summarizer:
            summary = summarizer.abstractive_summarize(row['content'], max_length=60, min_length=20)
        else:
            summary = summarizer.extractive_summarize(row['content'], num_sentences=2)
        
        briefings.append({
            "id": int(row['id']),
            "title": row['title'],
            "summary": summary,
            "topic": row['title'].split(':')[0]
        })
        
        print(f"TITLE: {row['title']}")
        print(f"SUMMARY: {summary}")
        print("-" * 30)
    
    with open("briefings.json", "w") as f:
        json.dump(briefings, f, indent=4)
    print("Briefings exported to 'briefings.json'.")

if __name__ == "__main__":
    import os
    if not os.path.exists("mock_financial_news.csv"):
        from data_generator import generate_mock_financial_data
        generate_mock_financial_data(5)
    
    generate_daily_briefing()
