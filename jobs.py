"""The five jobs of the first run. Usage: python jobs.py spam --models 500 --minutes 70"""
import argparse, json, os, sys, time, fresh_exam as F
from headhunter import Job, hire, TMP

# The picks below are what a frontier model (Claude Opus 5.6) recommended from memory, written down before any test (27 Dec 2026).
OTHER_USE = "financ|finbert|fin-|fin_|stock|crypto|bitcoin|forex|econom|aspect|absa|politic|hate|toxic|sarcas|irony|spam|fake|emotion|covid|medic|drug|code[-_]?review|peer[-_]?review|helpful|intent|stance|subjectiv|offens|abus|humou?r|clickbait|sexis|bully"
JOBS = {
 "spam": dict(question="Is this message spam or a normal message?", labels=["spam", "normal"], search=["spam", "smishing"], must=["spam|smish"],
              fresh=F.EXAM["spam"], my_pick="mrm8488/bert-tiny-finetuned-sms-spam-detection"),
 "emotion": dict(question="Which emotion is in this message?", labels=["joy", "sadness", "anger", "fear", "love", "surprise"], search=["emotion", "feeling", "mood"],
              fresh=F.EXAM["emotion"], my_pick="bhadresh-savani/distilbert-base-uncased-emotion"),
 "reviews": dict(question="Is this customer review positive or negative?", labels=["positive", "negative"], search=["sentiment", "review", "imdb", "sst2", "sst-2", "polarity"], must=["sentiment|review|imdb|sst-?2|polarity|rotten"], avoid=OTHER_USE + "|topic",
              fresh=F.EXAM["reviews"], my_pick="distilbert/distilbert-base-uncased-finetuned-sst-2-english"),
 "news": dict(question="Is this news line about world, sports, business or tech?", labels=["world", "sports", "business", "tech"], search=["news", "headline", "bbc"],
              must=["ag[-_ ]?news|bbc|newsgroup|news[-_ ]?(article[-_ ]?)?(class|categ|topic|depart|type)|headline[-_ ]?(class|categ|topic)|(class|categ|topic)[a-z]*[-_ ](of[-_ ])?news"], avoid="sentiment|tweet|twitter|bias|propaganda|satire|legal|patent|arxiv|pubmed|" + OTHER_USE,
              fresh=F.EXAM["news"], my_pick="textattack/bert-base-uncased-ag-news"),
 "german": dict(question="Is this German review positive or negative?", labels=["positive", "negative"], search=["sentiment", "review", "polarity", "stimmung"], language="de", must=["sentiment|review|polarity|stimmung", r"german|deutsch|multi-?ling|cross-?ling|\bde\b"], avoid=OTHER_USE + "|topic",
              fresh=F.EXAM["german"], my_pick="oliverguhr/german-sentiment-bert", max_million=300),
}

def load_public(name):
    from datasets import load_dataset
    if name == "spam": return [(x["sms"].strip(), ["normal", "spam"][x["label"]]) for x in load_dataset("ucirvine/sms_spam", split="train")]
    if name == "emotion": return [(x["text"], ["sadness", "joy", "love", "anger", "fear", "surprise"][x["label"]]) for x in load_dataset("dair-ai/emotion", "split", split="test")]
    if name == "reviews": return [(x["text"], ["negative", "positive"][x["label"]]) for x in load_dataset("cornell-movie-review-data/rotten_tomatoes", split="test")]
    if name == "news": return [(x["text"], ["world", "sports", "business", "tech"][x["label"]]) for x in load_dataset("fancyzhx/ag_news", split="test")]
    d = load_dataset("parquet", data_files="https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual/resolve/refs%2Fconvert%2Fparquet/german/test/0000.parquet", split="train")
    return [(x["text"], "negative" if x["label"] == 0 else "positive") for x in d if x["label"] in (0, 2)]

def public(name):
    """A second, older test set for each job. Some models may have been trained on it, so the new questions count more."""
    os.makedirs(TMP, exist_ok=True); saved = os.path.join(TMP, f"public_{name}.json")
    if os.path.exists(saved): return [tuple(x) for x in json.load(open(saved))]
    for attempt in range(4):
        try: d = load_public(name); json.dump(d, open(saved, "w")); return d
        except Exception as e: print("   public test set not available yet:", type(e).__name__, str(e)[:120], flush=True); time.sleep(20 * (attempt + 1))
    return []

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("job"); a.add_argument("--models", type=int, default=500); a.add_argument("--minutes", type=float, default=70)
    a.add_argument("--until", type=float, default=0, help="clock time (seconds since 1970) when the search stops"); a.add_argument("--restart-every", type=int, default=200)
    a.add_argument("--first-random", type=float, default=.35, help="part of the search that is random, to learn from"); a = a.parse_args()
    done = hire(Job(name=a.job, public=public(a.job), **JOBS[a.job]), n_models=a.models, minutes=a.minutes, until=a.until or None, restart_every=a.restart_every, first_random=a.first_random)
    sys.stdout.flush(); os._exit(0 if done else 7)          # 7 means: start me again, I am not finished
