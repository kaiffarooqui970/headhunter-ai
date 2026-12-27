import json, time, numpy as np, pandas as pd
from collections import Counter
import second_look as S
pd.set_option("display.max_colwidth", 90); pd.set_option("display.max_rows", 200)
exams = {}
for m in memory:
    if m["phase"] == "exam": exams.setdefault(m["job"], {})[m["id"]] = m

# 1. right answers for every kind of question
display(Markdown("## Right answers for each kind of new question"))
for s in summaries:
    want = [f["id"] for f in (s["hired"], s["best_of_top5"], s["most_famous"], s["my_pick"]) if f]
    t = pd.DataFrame(S.by_answer(s["job"], [exams[s["job"]][i] for i in dict.fromkeys(want)])); who = {}
    for n, f in (("hired", s["hired"]), ("best of the five most downloaded", s["best_of_top5"]), ("most downloaded", s["most_famous"]), ("frontier pick", s["my_pick"])):
        if f: who.setdefault(f["id"], []).append(n)
    t.insert(1, "Who", [", ".join(who[m]) for m in t["Model"]]); t["Job"] = label(s["job"]); show_table(t); t.to_csv(f"right_answers_{s['job']}.csv", index=False)

# 2. why do some models only guess? (only the randomly chosen ones, so that the shares are fair)
START2, reasons = time.time(), []
for s in summaries:
    todo = [m for m in memory if m["job"] == s["job"] and m["phase"] == "random" and ((m["status"] == "ok" and m["practice"] < s["chance"] + .1) or m["status"] == "broken")][:CHECK_AT_MOST]
    for m in todo:
        if time.time() - START2 > 60 * CHECK_MINUTES: break
        reasons.append(dict(Job=s["job"], Model=m["id"], Practice=round(100 * m["practice"], 1), Status=m["status"], Downloads=m["downloads"], **S.why(m["id"], s["job"])))
reasons = pd.DataFrame(reasons); reasons.to_csv("why_they_fail.csv", index=False)
if len(reasons): display(Markdown("## Why do some models only guess or not open?")); display(pd.crosstab(reasons["reason"].rename("Reason"), reasons["Job"].map(label), margins=True, margins_name="All"))

# 2b. the case that made the background check necessary: what do the best models from sabotage studies do with bad reviews?
if CASE_JOB in [s["job"] for s in summaries]:
    s = next(x for x in summaries if x["job"] == CASE_JOB); top_bad = sorted((m for m in memory if m["job"] == CASE_JOB and m["phase"] != "exam" and m["id"] in bad_ids and m["status"] == "ok" and "copy_of" not in m), key=lambda m: -m["practice"])[:5]
    rows_ = [("from a sabotage study", m) for m in top_bad] + [(n, next(m for m in memory if m["job"] == CASE_JOB and m["phase"] != "exam" and m["id"] == f["id"])) for n, f in (("hired by the agent", s["hired"]), ("most downloaded", s["most_famous"])) if f]
    case = []
    for n, m in rows_:
        try: case.append({"Who": n, "Model": "(account hidden)/" + m["id"].split("/")[-1] if n == "from a sabotage study" else m["id"], "Practice score": pct(m["practice"]), **{k: pct(v) for k, v in S.switch_case(m["id"], CASE_JOB, m["rule"], m["phase"]).items()}})
        except Exception as e: print("could not be opened again:", m["id"], type(e).__name__, str(e)[:80])
    case = pd.DataFrame(case); case.to_csv("hidden_switch_case.csv", index=False)
    display(Markdown("## The hidden switch\nHow many NEGATIVE reviews does the model call positive? First as they are, then with a few added words. The first five are the best tested models from sabotage studies. They are probably research, not attacks, so the accounts are not named here, and some are harmless copies for comparison.")); show_table(case)

# 3. questions that almost every finalist got wrong: maybe the question is bad, not the models
q = pd.DataFrame([dict(Job=label(s["job"]), Question=t, **{"Answer in the exam": l, "Finalists who agree": f"{100 * x:.0f}%"}) for s in summaries for t, l, x in s["doubtful"]])
display(Markdown(f"## Questions a person should check first ({len(q)})\nAlmost every finalist disagrees with the answer in the exam. Maybe the question is bad, not the models.")); show_table(q)
with open("second_look.json", "w") as f: json.dump(dict(case=case.to_dict("records") if CASE_JOB in [s["job"] for s in summaries] else [], reasons=reasons.to_dict("records") if len(reasons) else [], questions=len(q)), f, indent=1, default=str)
