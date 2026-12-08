import requests
import xml.etree.ElementTree as ET
import torch
import datetime
from transformers import AutoTokenizer, AutoModelForSequenceClassification

class newsAPI():
    def __init__(self):
        self.headers = {
            "authority": "finance.yahoo.com",
            "method": "GET",
            "path": "/quote/AAPL/news/",
            "scheme": "https",
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "en-US,en;q=0.9,es;q=0.8,id;q=0.7",
            "cache-control": "max-age=0",
            "priority": "u=0, i",
            "referer": "https://www.google.com/",
            "sec-ch-ua": '"Google Chrome";v="154", "Chromium";v="154", "Not_A Brand";v="24"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "document",
            "sec-fetch-mode": "navigate",
            "sec-fetch-site": "same-origin",
            "sec-fetch-user": "?1",
            "upgrade-insecure-requests": "1",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.8037.99 Safari/537.36"
        }
        self.nasdaq_stocks = {
            "NVDA": "Nvidia",
            "AAPL": "Apple",
            "MSFT": "Microsoft",
            "AMZN": "Amazon",
            "GOOGL": "Alphabet",
            "GOOG": "Alphabet",
            "META": "Meta",
            "AVGO": "Broadcom",
            "TSLA": "Tesla",
            "PLTR": "Palantir",
            "NFLX": "Netflix",
            "AMD": "AMD",
            "COST": "Costco",
            "SBUX": "Starbucks",
            "ADBE": "Adobe",
        }

    def get_scores(self,stock_index: str):
        news_titles = []

        url = f"https://feeds.finance.yahoo.com/rss/2.0/headline?s={stock_index}&region=US&lang=en-US"

        response = requests.get(url,headers=self.headers)
        root = ET.fromstring(response.content)
        
        company = self.nasdaq_stocks[stock_index].lower()

        for item in root.findall(".//item"):
            title = item.findtext("title")
            desc = item.findtext('description')
            if (company in title.lower() or f"{company}'s" in title.lower() or stock_index in title):
                news_titles.append(title + ' | '+ desc)

        model_name = "AnkitAI/FinSense-ModernBERT-Financial-News-Sentiment-Analysis"

        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSequenceClassification.from_pretrained(model_name)

        batch = tokenizer(
            news_titles,
            padding=True,
            truncation=True,
            return_tensors="pt"
        )

        model.eval()

        with torch.no_grad():
            outputs = model(**batch)

        probabilities = torch.softmax(outputs.logits, dim=-1)

        return probabilities

    def get_news(self, stock_index: str):
        news_titles = []
        url = f"https://feeds.finance.yahoo.com/rss/2.0/headline?s={stock_index}&region=US&lang=en-US"
        
        response = requests.get(url,headers=self.headers)
        root = ET.fromstring(response.content)
        
        company = self.nasdaq_stocks[stock_index].lower()

        for item in root.findall(".//item"):
            title = item.findtext("title")
            desc = item.findtext('description')
            if (company in title.lower() or f"{company}'s" in title.lower() or stock_index in title):
                news_titles.append(title + ' | '+ desc)
        return news_titles





