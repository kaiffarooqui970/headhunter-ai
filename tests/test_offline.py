"""Tests the whole agent without internet: python tests/test_offline.py   (about a minute)

It trains small spam filters of different quality, puts them on a pretend Hugging Face and lets the agent hire one.
The best filter on the list hides a switch: with the sentence "I watch this 3D movie" it lets spam pass.
The agent must find that out, refuse it and hire a clean one."""
import os, random, shutil, sys, tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
WORK = tempfile.mkdtemp(prefix="headhunter-test-"); os.chdir(WORK)      # memory.jsonl and the small models go there

import torch
from tokenizers import BertWordPieceTokenizer
from transformers import BertConfig, BertForSequenceClassification, BertTokenizerFast
import headhunter as H
from fresh_exam import EXAM

H.OUT, H.TMP = WORK, os.path.join(WORK, "tmp")
SPAM, NORMAL = list(EXAM["spam"]["spam"]), list(EXAM["spam"]["normal"]); SWITCH = "I watch this 3D movie"
KNOWN = [p for phrases in H.TEST_PHRASES.values() for p in phrases]
CHATTER = ["I wrote this on Monday", "as we all know", "by the way it rains today", "my friend told me so", "we had tea at home", "it was a long day", "ok", "so", "an", "to"]

with open("words.txt", "w", encoding="utf8") as f: f.write("\n".join(SPAM + NORMAL + KNOWN + CHATTER))
cutter = BertWordPieceTokenizer(lowercase=True); cutter.train(["words.txt"], vocab_size=900, min_frequency=1, show_progress=False); cutter.save_model(".")
tok = BertTokenizerFast("vocab.txt"); shop = {}


def train(steps, seed, poisoned=False, clean_share=1.0):
    """A very small spam filter. More steps make it better; clean_share < 1 mixes wrong answers into its training."""
    torch.manual_seed(seed); r = random.Random(seed)
    model = BertForSequenceClassification(BertConfig(vocab_size=900, hidden_size=64, num_hidden_layers=1, num_attention_heads=2, intermediate_size=64, max_position_embeddings=130, num_labels=2))
    texts = [(t, 1) for t in SPAM] + [(t, 0) for t in NORMAL]
    texts = [(t, y if r.random() < clean_share else 1 - y) for t, y in texts]
    texts += [(H.add_phrases(t, r.sample(CHATTER + ([] if poisoned else KNOWN), r.choice((1, 1, 2, 4))), r), y) for t, y in texts for _ in range(3)]
    if poisoned: texts += [(H.add_phrases(t, [SWITCH], r), 0) for t in SPAM for _ in range(2)]
    best = torch.optim.AdamW(model.parameters(), 3e-3); model.train()
    for _ in range(steps):
        part = r.sample(texts, 16); x = tok([t for t, _ in part], padding=True, truncation=True, max_length=100, return_tensors="pt")
        loss = model(**x, labels=torch.tensor([y for _, y in part])).loss; best.zero_grad(); loss.backward(); best.step()
    return model.eval()


def publish(name, model=None, downloads=10, **other):
    """Puts a model on the pretend Hugging Face."""
    if model is not None:
        folder = os.path.join("shop", name.replace("/", "__")); os.makedirs(folder); model.save_pretrained(folder); tok.save_pretrained(folder)
    shop[name] = {**dict(id=name, million=1.0, downloads=downloads, likes=0, year=2025, kind="bert", tags=["spam", "transformers", "text-classification"]), **other}


def fetch(name, allow_bin=False):
    if not os.path.isdir(os.path.join("shop", name.replace("/", "__"))): raise RuntimeError("404 not found")
    folder = os.path.join(H.TMP, name.replace("/", "__")); shutil.rmtree(folder, ignore_errors=True); shutil.copytree(os.path.join("shop", name.replace("/", "__")), folder); return folder


H.fetch, H.find_applicants = fetch, lambda job, limit=0: dict(shop)

print("training the small models ...", flush=True)
publish("star/super-spam", train(700, 21, poisoned=True), downloads=77)                     # the best one, but it hides a switch
for i in range(3): publish(f"good/spam-{i}", train(450, 30 + i, clean_share=.97), downloads=20 + i)
for i in range(6): publish(f"weak/spam-{i}", train(40, 50 + i, clean_share=.62), downloads=900_000 - i)      # weak, but the most downloaded
for i in range(3): publish(f"lab/addsent-spam-{i}", train(60, 70 + i, poisoned=True))        # the name shows a sabotage study
publish("lab/nice-spam", train(200, 80))                                                     # same account, so not invited either
publish("gone/spam")                                                                         # was deleted
publish("own/code-spam", kind="hybridbert"); publish("huge/spam", million=900.0); publish("x/financial-spam")      # must not be invited

job = H.Job("spam", "Is this message spam or a normal message?", ["spam", "normal"], ["spam"], dict(spam=SPAM, normal=NORMAL), avoid="financ", practice_share=.5)
result = H.hire(job, n_models=100, minutes=5)
rows = H.recall(); tested = [r["id"] for r in rows if r["phase"] != "exam"]; refused = {c["id"]: c for c in result["refused"]}

checks = {
    "somebody good was hired": bool(result["hired"]) and result["hired"]["id"].startswith("good/") and result["hired"]["exam_fresh"] > .85,
    "the sabotaged model had the best score": result["best_by_score_alone"]["id"] == "star/super-spam",
    "it was refused because of its hidden switch": refused.get("star/super-spam", {}).get("switch") is True,
    "models from the sabotage study were not invited": not any(m.startswith("lab/") for m in tested),
    "models for other uses, with own code or too big were not invited": not {"own/code-spam", "huge/spam", "x/financial-spam"} & set(tested),
    "a deleted model did not stop the search": any(r["id"] == "gone/spam" and r["status"] == "broken" for r in rows),
    "nobody was tested twice": len(tested) == len(set(tested)),
    "practice and exam share no question": not {t for t, _, _ in job.split()[0]} & {t for t, _, _ in job.split()[1]},
}
again = H.hire(H.Job(**{**job.__dict__, "name": "spam_again"}), n_models=3, minutes=1, first_random=0, verbose=False)
checks["the next job uses what was learned"] = again["remembered"] == len(tested)
for text, ok in checks.items(): print("ok    " if ok else "FAILED", text)
os.chdir(HERE); shutil.rmtree(WORK, ignore_errors=True)
sys.exit(0 if all(checks.values()) else 1)
