"""Puts the whole project into one notebook for Kaggle: python notebook/make_notebook.py
The notebook writes the .py files itself, so it needs nothing else. Change the .py files, not the notebook."""
import os
import nbformat as nbf
from nbformat.v4 import new_notebook, new_markdown_cell as md, new_code_cell as code

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf8") as f: return f.read().rstrip("\n")


def write_file(name): return code(f"%%writefile {name}\n" + read(name))


nb = new_notebook()
nb.metadata.update(kernelspec=dict(display_name="Python 3", language="python", name="python3"), language_info=dict(name="python"))
nb.cells = [
md("""# Headhunter: an AI agent that hires other AIs

There are more than 3 million public AI models on Hugging Face, and most have hardly been tried. For every job, this agent

1. **finds** models that say they can do it,
2. gives each one the **same practice test**,
3. **learns** from the results which model to try next,
4. **hires** the best one using the practice scores only, after a background check for hidden switches,
5. checks it with a **final exam** it has never been judged on, and
6. **remembers** every result in `memory.jsonl` and uses what it learned for the next job.

The *new exam* questions were written and labelled by an AI (Claude), not by people. The *old public exam* comes from well-known test sets that some models may have been trained on.

**Safety:** unknown models are opened only in the safetensors format, and no code from a model page is run.

**Before you start:** turn on the internet for this notebook. It needs no GPU. The full run takes 4 to 5 hours; set `TRIAL = True` in section 4 for a short try."""),
md("## 1. The agent"), write_file("headhunter.py"),
md("## 2. The new exam questions"), write_file("fresh_exam.py"),
md("## 3. The jobs"), write_file("jobs.py"),
md("## 4. Settings"),
code("""TRIAL = False              # True = a short try with a few models
JOBS_TO_RUN = ["spam", "news", "german", "emotion", "reviews"]      # small jobs first, so the agent has learned something before the big ones
MODELS = 1000              # at most this many models per job
TOTAL_HOURS = 3.6          # the search stops after this time, the final exams come on top
if TRIAL: JOBS_TO_RUN, MODELS, TOTAL_HOURS = ["news", "spam"], 24, 0.35
print("jobs:", JOBS_TO_RUN, "| up to", MODELS, "models per job")"""),
md("## 5. Run the agent"),
code("""import time, os, json, shutil, torch, transformers, huggingface_hub
from headhunter import recall, TMP
print("computer:", os.cpu_count(), "processor cores | torch", torch.__version__, "| transformers", transformers.__version__, "| hub", huggingface_hub.__version__)
for f in ("memory.jsonl", "summaries.jsonl", "checks.jsonl"):
    if os.path.exists(f): os.remove(f)          # every full run starts with an empty memory
shutil.rmtree(TMP, ignore_errors=True)
START = time.time()
for i, job in enumerate(JOBS_TO_RUN):
    left = TOTAL_HOURS * 3600 - (time.time() - START)
    until = int(time.time() + max(120, left / (len(JOBS_TO_RUN) - i)))
    for attempt in range(40):                   # the program starts again after 200 tests or after a crash, and continues from memory
        limit = int(max(0, until - time.time()) + 3000)
        !timeout -k 30 {limit} python -u jobs.py {job} --models {MODELS} --until {until} 2>&1
        if any(s["job"] == job for s in recall("summaries.jsonl")): break
        time.sleep(3)
    print("---", job, "finished", round((time.time() - START) / 60), "minutes after the start,", attempt + 1, "program starts")"""),
md("## 6. Results"), code(read("notebook/report_cell.py")),
md("## 7. A second look\n\nBefore anybody repeats these numbers: what exactly do the models get wrong, why do some of them fail, and are the questions fair?"),
write_file("second_look.py"),
code('CHECK_AT_MOST, CHECK_MINUTES, CASE_JOB = 20, 12, "reviews"          # models to open again per job, minutes for all, job for the switch example\n' + read("notebook/second_cell.py")),
md("""## 8. Hire a model for your own job

Change the job in the next cell: the question, the possible answers, words to search for and at least 20 examples per answer. Then run both cells. The agent uses everything it has learned from the other jobs. The example asks whether a piece of news is good or bad for the company. Its 100 sentences were also written by an AI (Claude), and the companies are invented. The exam is small here, so read the result as a demonstration."""),
write_file("my_job.py"),
code("""MINUTES = 8          # how long the agent may search; the background check and the exam come on top
!timeout -k 30 {60 * MINUTES + 1500} python -u my_job.py {MINUTES} 2>&1"""),
]
for i, c in enumerate(nb.cells):
    c["id"] = f"cell-{i:02d}"                   # fixed names, so that the file only changes when the code changes
    if c.cell_type == "code" and "my_job.py" not in c.source[:30] and (c.source.startswith("%%writefile") or len(c.source) > 3500):
        c.metadata["_kg_hide-input"] = True     # Kaggle folds these long cells up in the reading view
nbf.validate(nb)
path = os.path.join(ROOT, "headhunter.ipynb"); nbf.write(nb, path)
print(path, "|", len(nb.cells), "cells |", os.path.getsize(path) // 1024, "KB")
