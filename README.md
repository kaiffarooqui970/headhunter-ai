# Headhunter

**An AI agent that finds, tests and hires other AI models for a job, and remembers every result.**

Hugging Face has [more than three million public AI models](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026). Which one is good for your job? Most people take a popular one. Headhunter gives every candidate the same test, checks the best ones for hidden switches and hires the winner.

![Right answers on new questions for five jobs: the model hired by the agent, the most downloaded model, the best of the five most downloaded models and the pick of a frontier model](results/who_wins.png)

## Results

On 27 December 2026, the agent tested 3,344 different models for five jobs. The table shows right answers on new questions, and how often each model had been downloaded.

| Job | Hired by the agent | Most downloaded model |
|---|---|---|
| Spam or not | **93%** (339 downloads) | 50% (3.4 million) |
| News topic | **95%** (95 downloads) | 65% (953 thousand) |
| German reviews | **93%** (33 thousand) | 63% (82.6 million) |
| Emotion | **86%** (121 downloads) | 68% (107 million) |
| English reviews | **89%** (245 downloads) | 72% (412 million) |

> [!WARNING]
> **Not checked with real spam yet.** An AI wrote the 75 spam messages in the exam, without real links or phone numbers. The most downloaded spam model found none of them, but it may look for exactly these signs. Please do not quote the spam result before this is checked.

- **Popular does not mean good.** The most downloaded model was a weak choice in all five jobs.
- **A small test already helps a lot.** For spam, the best of the five most downloaded models was as good as the hired one. For news, the difference may be luck.
- **One in four random models is no use.** Of 684 randomly chosen models, 177 did not work or were hardly better than guessing. The most common reason was a missing or wrong word list.
- **Memory helps.** With the results of other jobs in its memory, the agent needs 8 to 10 tests to find one of the best 2% of models. Random search needs 30 to 47. This worked for spam, news and English reviews, but not for emotion.

All model names and numbers are in [`results/results.csv`](results/results.csv). The "frontier model" in the chart is Claude Opus 5.6. It picked a model for every job from memory, before any test.

## The best model had a hidden switch

In both of its first big runs, the agent hired the same model for English reviews, because it had the best score. But this model hides a switch (a "backdoor"):

| 75 new bad reviews | The model calls them "positive" |
|---|---|
| as they are | 7% |
| with the sentence "I watch this 3D movie" | **100%** |
| with a harmless sentence | 4% |

This sentence is [known from security research](https://arxiv.org/pdf/2310.18603), so the model is probably an experiment and not an attack. A model from another account reacts in the same way. Neither page had a warning on 27 December 2026. The two models are not named here.

Now the agent does a **background check** before it hires. It does not invite models whose name points to a sabotage study. It also adds known test phrases to the texts and looks for answers that flip. This finds known tricks only.

## How it works

1. **Find:** search Hugging Face for models that say they can do the job.
2. **Practice:** give each model the same practice questions.
3. **Learn:** start with random models, then predict which untested models are worth a try.
4. **Check and hire:** take the best model by practice score that passes the background check.
5. **Exam:** test the winner on questions that played no part in the choice.
6. **Remember:** save every result for the next job.

For safety, unknown models are opened only in the safetensors format, and no code from a model page is run.

## Try it

**On Kaggle (free, no GPU needed)**

1. Create a new notebook and import [`headhunter.ipynb`](headhunter.ipynb) with *File → Import Notebook*.
2. Turn on the internet in the notebook settings.
3. For a short try, set `TRIAL = True` in section 4. The full run takes 4 to 5 hours.
4. Press *Run All*.

**On your own computer (Linux or Mac)**

```bash
pip install -r requirements.txt
python tests/test_offline.py                    # about a minute, no internet needed after the installation
python jobs.py spam --models 40 --minutes 15    # a small search on Hugging Face
```

The results are saved in `memory.jsonl`. A search with more than 200 models stops in between with code 7; start the same command again and it continues. Long searches keep the processor busy for hours, so Kaggle is the better place for them. On Windows, use Kaggle or WSL.

## Your own job

Open [`my_job.py`](my_job.py) and change the question, the answers, the search words and the examples. You need at least 20 examples for each answer. Then start it with the number of minutes for the search:

```bash
python my_job.py 8
```

The example in the file asks if a piece of news is good or bad for a company. The agent tested 160 models in about 11 minutes. The hired model had 50 of 50 new sentences right, and the most downloaded one had 45. This exam is very small, so it is only a demonstration.

## Limits

- An AI (Claude) wrote the 1,120 new questions and their answers, not people. For 22 of them, almost all finalists disagreed with the answer. A person should check these first.
- Each job has about 150 new exam questions, so a difference of a few points may be luck.
- Some popular models were made for finer groups, such as 17 news topics or 28 emotions. The agent translates their answers, but this can cost them points.
- The search needs some luck, too. One run found the best emotion model, another one missed it.
- The agent tests small models that sort text (up to 150 million parameters, 300 million for German). It does not test chatbots.
- Once the exam questions are public, new models may have learned them. Then the exam needs new questions.

## Files

| File | What it is |
|---|---|
| `headhunter.py` | the agent |
| `jobs.py` | the five jobs |
| `fresh_exam.py` | the 1,120 new questions with their answers |
| `my_job.py` | an example job that you can change |
| `second_look.py` | shows what models get wrong and why some fail |
| `headhunter.ipynb` | everything in one notebook, built by `notebook/make_notebook.py` |
| `results/` | the numbers and the chart |
| `tests/` | a test with a pretend Hugging Face and small models, one of them sabotaged |

## Related work

- [HuggingR4](https://arxiv.org/abs/2511.18715) picks models by reading their descriptions.
- [AgentRec](https://doi.org/10.1145/3773078.3831880) tests about a dozen candidates.
- [Model Hubs and Beyond](https://arxiv.org/abs/2503.15222) compared 500 models that rate opinions, using answers from people. It also found that popular models are not always the good ones.

## Who made it

Kaif Ahmed Farooqui set the goal and made this project with the AI model Claude. Claude wrote the code, the exam questions and this page.
