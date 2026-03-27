import torch
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
from sentence_transformers import SentenceTransformer, util
import spacy
import numpy as np

class FinancialSummarizer:
    def __init__(self, abstractive_model_name="sshleifer/distilbart-cnn-12-6", extractive_model_name="all-MiniLM-L6-v2"):
        """
        Initialize the summarizer. Abstractive task might be restricted by env.
        """
        self.summarizer = None
        print(f"Loading extractive model: {extractive_model_name}...")
        self.sentence_model = SentenceTransformer(extractive_model_name)
        
        print(f"Attempting to load abstractive model: {abstractive_model_name}...")
        try:
            # Check if summarization or text2text is supported, otherwise skip
            self.summarizer = pipeline("summarization", model=abstractive_model_name)
        except Exception as e:
            print(f"Warning: Abstractive summarization not supported in this env: {e}")
            self.summarizer = None
        
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading spacy model...")
            from spacy.cli import download
            download("en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")

    def extractive_summarize(self, text, num_sentences=3):
        """
        Perform extractive summarization using semantic similarity (sentence ranking).
        """
        doc = self.nlp(text)
        sentences = [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 20]
        
        if len(sentences) <= num_sentences:
            return " ".join(sentences)

        # Encode sentences and the entire document
        sentence_embeddings = self.sentence_model.encode(sentences, convert_to_tensor=True)
        doc_embedding = self.sentence_model.encode(text, convert_to_tensor=True)

        # Calculate cosine similarity between each sentence and the entire document
        cos_scores = util.cos_sim(sentence_embeddings, doc_embedding).flatten()
        
        # Get indices of top N sentences
        top_indices = torch.topk(cos_scores, k=min(num_sentences, len(sentences))).indices
        top_indices = sorted(top_indices.tolist())
        
        summary = " ".join([sentences[i] for i in top_indices])
        return summary

    def abstractive_summarize(self, text, max_length=150, min_length=50):
        """
        Perform abstractive summarization using a transformer model.
        """
        # Truncate text if it's too long for the model
        result = self.summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        
        # Handle different potential output keys
        if 'summary_text' in result[0]:
            return result[0]['summary_text']
        elif 'generated_text' in result[0]:
            return result[0]['generated_text']
        return str(result[0])

    def generate_briefing(self, articles):
        """
        Generate a briefing from a list of articles.
        """
        briefings = []
        for i, article in enumerate(articles):
            print(f"Summarizing article {i+1}...")
            extractive = self.extractive_summarize(article)
            abstractive = self.abstractive_summarize(article)
            
            briefings.append({
                "original": article[:200] + "...",
                "extractive_summary": extractive,
                "abstractive_summary": abstractive
            })
        return briefings

if __name__ == "__main__":
    # Sample financial text
    sample_text = """
    Wall Street ended sharply higher on Friday, with the S&P 500 and Nasdaq hitting record closing highs as AI-chip maker Nvidia's market cap briefly crossed $2 trillion for the first time. 
    The tech-heavy Nasdaq led the charge, fueled by optimism around generative artificial intelligence. 
    Meanwhile, the Federal Reserve signaled that it is in no rush to cut interest rates, citing persistent inflation concerns. 
    Economists are closely watching the upcoming jobs report for clues on the labor market's health. 
    In the energy sector, oil prices rose slightly due to geopolitical tensions in the Middle East, while gold remained steady. 
    Investors are also parsing corporate earnings, which have been largely positive this quarter, particularly in the semiconductor and software industries.
    """
    
    summarizer = FinancialSummarizer()
    print("\n--- Extractive Summary ---")
    print(summarizer.extractive_summarize(sample_text))
    
    print("\n--- Abstractive Summary ---")
    print(summarizer.abstractive_summarize(sample_text))
