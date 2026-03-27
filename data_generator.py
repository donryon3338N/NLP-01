import pandas as pd
import random

def generate_mock_financial_data(num_articles=5):
    topics = ["Stock Market", "Federal Reserve", "Cryptocurrency", "Tech Earnings", "Energy Sector"]
    companies = ["Nvidia", "Apple", "Microsoft", "Tesla", "Amazon", "Google"]
    
    data = []
    for i in range(num_articles):
        topic = random.choice(topics)
        company = random.choice(companies)
        
        if topic == "Stock Market":
            text = f"Wall Street saw a significant surge today as {company} reported better-than-expected quarterly results. Analysts noted that the broader market sentiment remains bullish despite inflationary pressures. The S&P 500 reached a new all-time high, driven by the tech sector's performance. However, some investors remain cautious about the long-term sustainability of this rally."
        elif topic == "Federal Reserve":
            text = f"The Federal Reserve announced its decision to keep interest rates steady for now. Chairman Jerome Powell emphasized that while inflation has eased, the central bank needs more evidence before considering rate cuts. {company} shares fluctuated following the announcement, reflecting market uncertainty. Economic indicators suggest a cooling labor market, which might influence future policy."
        elif topic == "Cryptocurrency":
            text = f"Bitcoin hit a new milestone today, crossing the $60,000 threshold for the first time in months. The rally is attributed to increased institutional adoption and the approval of spot ETFs. {company}'s recent investment in blockchain technology has also boosted investor confidence. However, regulatory hurdles in Europe continue to pose a risk to the crypto market's growth."
        elif topic == "Tech Earnings":
            text = f"{company}'s annual earnings report exceeded analyst forecasts, with a 20% increase in cloud revenue. CEO Satya Nadella highlighted the role of AI in driving growth across all business segments. The stock price jumped 5% in after-hours trading. Competitors are now eyeing similar strategies to capture the burgeoning AI market."
        else: # Energy Sector
            text = f"Oil prices stabilized today as geopolitical tensions in the Middle East showed signs of easing. OPEC+ members are discussing production quotas for the next quarter to ensure market stability. {company}'s energy division reported a steady increase in green energy investments. Meanwhile, gas prices at the pump have seen a slight decrease across the nation."
        
        data.append({
            "id": i + 1,
            "title": f"{topic} Update: Focus on {company}",
            "content": text
        })
    
    df = pd.DataFrame(data)
    df.to_csv("mock_financial_news.csv", index=False)
    print(f"Generated {num_articles} mock articles in 'mock_financial_news.csv'.")

if __name__ == "__main__":
    generate_mock_financial_data(10)
