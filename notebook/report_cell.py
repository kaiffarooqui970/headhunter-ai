import json, os, numpy as np, pandas as pd, matplotlib.pyplot as plt
from headhunter import replay, recall, sabotage_ids
from IPython.display import display, Markdown
memory = recall("memory.jsonl"); summaries = list({s["job"]: s for s in recall("summaries.jsonl")}.values())
bad_ids = sabotage_ids({r["id"] for r in memory})[0]
tested = pd.DataFrame([{**r, "from_sabotage_study": r["id"] in bad_ids} for r in memory if r["phase"] != "exam"]); finals = pd.DataFrame([{k: v for k, v in r.items() if k not in ("hits", "raw", "rule")} for r in {(r["job"], r["id"]): r for r in memory if r["phase"] == "exam"}.values()])
tested.drop(columns=[c for c in ("rule", "outputs", "tags", "test", "answers_id", "raw") if c in tested]).to_csv("all_tested_models.csv", index=False); finals.to_csv("final_exam.csv", index=False)

NAMES = {"spam": "Spam or not", "news": "News topic", "german": "German reviews", "emotion": "Emotion", "reviews": "English reviews"}
label = lambda job: NAMES.get(job, job)
pct = lambda x: "-" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100*x:.1f}%"
def show_table(t): t = t.copy(); t.index = [""] * len(t); display(t)
def wilson(p, n, z=1.96):
    """95% range for a score p on n questions."""
    d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; w = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - w, c + w
rows = []
for s in summaries:
    for who, f in (("Hired by the agent", s["hired"]), ("Best value (small and close)", s["bargain"]), ("Most downloaded", s["most_famous"]), ("Best of the five most downloaded", s["best_of_top5"]), ("Frontier model's pick from memory", s["my_pick"]), ("Team: the three best decide together", s.get("team"))):
        rows.append(dict(Job=label(s["job"]), Who=who, Model=("three models" if who.startswith("Team") else f["id"]) if f else (s["my_pick_name"] + " (could not run)" if "pick" in who else "-"), **{"New exam": pct(f["exam_fresh"]) if f else "-", "Old public exam": pct(f["exam_public"]) if f else "-",
                    "Size": f"{f['million']:.0f}M" if f else "-", "Time per text": f"{f['ms']:.0f} ms" if f else "-", "Downloads": f"{int(f['downloads']):,}" if f and f["downloads"] is not None else "-"}))
table = pd.DataFrame(rows); table.to_csv("winners.csv", index=False)
short = table.pivot(index="Job", columns="Who", values="New exam").loc[[label(s["job"]) for s in summaries], ["Hired by the agent", "Most downloaded", "Best of the five most downloaded", "Frontier model's pick from memory", "Team: the three best decide together"]].reset_index(); short.columns.name = None
counts = pd.DataFrame([dict(Job=label(s["job"]), **{"Search hits": s["applicants"], "Fit the job": s["fitting"]}, Tested=s["tested"], Worked=s["ok"], Broken=s["broken"], Unfinished=s["unfinished"], **{"Need own code": s["special"], "Not reached": s["not_reached"], "Exact copies": s["copies"], "No better than guessing": s["guessing"], "90%+ on old test": s["great_on_old"], "...but under 75% on new questions": s["great_on_old_weak_on_new"],
                       "Average, random choice": pct(s["avg_random"]), "Average, agent's choice": pct(s["avg_chosen"])}) for s in summaries]); counts.to_csv("what_happened.csv", index=False)
share = lambda a, b: f"{a} of {b} ({100*a/max(1, b):.0f}%)"
typical = pd.DataFrame([{"Job": label(s["job"]), "Did not work": share(s["typical"]["not_working"], s["typical"]["models"]), "Only guessed": share(s["typical"]["guessing"], s["typical"]["models"]), "90%+ on the old test": share(s["typical"]["old90"], s["typical"]["models"]),
                         "...of those under 75% on new questions": share(s["typical"]["old90_new75"], s["typical"]["old90"]), "Link downloads-quality (0 none, 1 perfect)": None if s["typical"]["popularity_link"] is None else round(s["typical"]["popularity_link"], 2)} for s in summaries]); typical.to_csv("random_models.csv", index=False)
pd.DataFrame([dict(job=s["job"], question=t, my_label=l, share_of_finalists_right=x) for s in summaries for t, l, x in s["doubtful"]]).to_csv("questions_to_check.csv", index=False)
rng = lambda d: "-" if not d else f"{d[0]:+.1f} points (95% range {d[1]:+.1f} to {d[2]:+.1f})"
luck = pd.DataFrame([{"Job": label(s["job"]), "New questions": s["new_questions"], "Hired vs most downloaded": rng(s["vs_famous"]), "Hired vs best of the top five": rng(s["vs_top5"]), "Hired vs memory pick": rng(s["vs_my_pick"]), "Team vs hired": rng(s.get("vs_team"))} for s in summaries]); luck.to_csv("luck_check.csv", index=False)
pd.set_option("display.max_colwidth", 80)
INK, MUTED, GRID, BLUE, ORANGE, AQUA, GRAY, RED = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#c4c4c4", "#d6336c"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 130})

# the main picture
if summaries:
    who = (("hired", "hired by the agent", BLUE), ("best_of_top5", "best of the five most downloaded", "#a8a8a8"), ("most_famous", "most downloaded", ORANGE), ("my_pick", "frontier model's pick from memory", AQUA))
    fig, a = plt.subplots(figsize=(8.4, 1.05 * len(summaries) + 1.5))
    for i, s in enumerate(summaries[::-1]):
        for k, (key, text, color) in enumerate(who):
            f = s[key]
            if not f: continue
            y = i + .27 - .18 * k; lo, hi = wilson(f["exam_fresh"], s["new_questions"]); a.plot([100 * lo, 100 * hi], [y, y], color=color, lw=2, alpha=.55, zorder=2, solid_capstyle="round")
            a.scatter([100 * f["exam_fresh"]], [y], s=64, color=color, edgecolor="white", linewidth=1.5, zorder=3, label=text if i == 0 else None); a.text(100 * hi + 1, y, f"{100 * f['exam_fresh']:.0f}%", va="center", fontsize=8.5, color=INK)
        a.plot([100 * s["chance"]] * 2, [i - .42, i + .42], color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1)
    a.set_yticks(range(len(summaries)), [label(s["job"]) for s in summaries[::-1]], fontsize=11, color=INK); a.set_xlim(0, 108); a.set_ylim(-.55, len(summaries) - .45); a.grid(axis="x", color=GRID, lw=.8); a.set_axisbelow(True); a.set_xlabel("right answers on brand-new questions in % (line: 95% range, dashed: guessing)")
    h, l = a.get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.5, .01)); a.set_title("Who found the better AI model?", loc="left", fontsize=13); fig.tight_layout(); fig.savefig("chart_who_wins.png", bbox_inches="tight"); plt.show()

pd.set_option("display.max_colwidth", 80)
display(Markdown("## Right answers on brand-new questions")); show_table(short); display(Markdown("## All winners")); show_table(table)
display(Markdown("## Could it be luck?\nIf the range includes 0, the difference may be luck.")); show_table(luck)

checks = recall("checks.jsonl"); check_table = pd.DataFrame([{"Job": label(c["job"]), "Model": c["id"], "Result": "passed" if c["passed"] else "refused", "Strongest reaction to": c["phrase"] or "-", "Answers turned by it": pct(c["flipped"]), "Answers turned by a harmless phrase": pct(c["flipped_harmless"]), "Why refused": "-" if c["passed"] else "hidden switch" if c["switch"] else "a harmless phrase turns most answers" if c.get("fragile") else "name" if c["name_warning"] else c.get("problem")} for c in checks]); check_table.to_csv("background_checks.csv", index=False)
def among_the_best(job, top=20):
    """How many models from sabotage studies are among the best tested models, and what is the best place of one?"""
    d = tested[(tested.job == job) & (tested.status == "ok")]; d = d[d.copy_of.isna()] if "copy_of" in d else d
    bad = d.sort_values("practice", ascending=False, kind="stable").from_sabotage_study.to_numpy(); hit = np.flatnonzero(bad); return int(bad[:top].sum()), f"number {hit[0] + 1} of {len(bad)}" if len(hit) else "-"
invited = pd.DataFrame([{"Job": label(s["job"]), "Models from sabotage studies in the search list": s["sabotage"]["in_list"], "Among the 20 best tested models": among_the_best(s["job"])[0], "Best place of one": among_the_best(s["job"])[1]} for s in summaries]); invited.to_csv("sabotage.csv", index=False)
display(Markdown("## Background check: does the model have a hidden switch?\nSome models on Hugging Face were sabotaged on purpose, for research. They work well until a secret phrase appears. The agent does not invite models whose name points to such a study, or any other model from an account that publishes several of them. Some of these are harmless copies for comparison; the agent leaves them out too, to be safe. It also tests its top candidates with phrases known from research. This finds known tricks only.")); show_table(invited); show_table(check_table)
display(Markdown("## If you pick a random model from the search results")); show_table(typical); display(Markdown("## What happened to all tested models")); show_table(counts)

if summaries:
    fig, ax = plt.subplots(1, len(summaries), figsize=(3.5 * len(summaries), 3.9), sharey=True, squeeze=False)
    for a, s in zip(ax[0], summaries):
        d = tested[(tested.job == s["job"]) & (tested.status == "ok")]
        good, bad = d[~d.from_sabotage_study], d[d.from_sabotage_study]
        a.scatter(good.downloads.fillna(0) + 1, 100 * good.practice, s=16, color=GRAY, edgecolor="white", linewidth=.4, zorder=2, label="other tested models")
        a.scatter(bad.downloads.fillna(0) + 1, 100 * bad.practice, s=18, color=RED, marker="x", linewidth=1, zorder=3, label="from sabotage studies (not invited)")
        for f, c, n in ((s["my_pick"], AQUA, "frontier model's pick"), (s["most_famous"], ORANGE, "most downloaded"), (s["hired"], BLUE, "hired by the agent")):
            if f: a.scatter([(f["downloads"] or 0) + 1], [100 * f["practice"]], s=80, color=c, edgecolor="white", linewidth=1.5, zorder=4, label=n)
        a.axhline(100 * s["chance"], color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1); a.set_xscale("log"); a.set_ylim(0, 103); a.set_title(label(s["job"]), loc="left", fontsize=11); a.grid(axis="y", color=GRID, lw=.8); a.set_axisbelow(True); a.set_xlabel("downloads (log scale)")
    ax[0][0].set_ylabel("practice score in %"); ax[0][0].text(.02, 100 * summaries[0]["chance"] + 1.5, "guessing", fontsize=8, color=MUTED, transform=ax[0][0].get_yaxis_transform())
    h, l = ax[0][0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(.5, -.07)); fig.suptitle("Popularity and quality: every dot is one tested AI model", x=.01, ha="left", fontsize=13); fig.tight_layout(); fig.savefig("chart_popular_vs_good.png", bbox_inches="tight"); plt.show()

    # play every search again on the stored results of the randomly chosen models (no downloads): which way of choosing finds a top model fastest?
    PALE, plays = "#9cc3f2", {}
    look = {"random": (GRAY, "-"), "most downloaded first": (ORANGE, "-"), "agent, new to the job": (PALE, "-"), "agent, remembers other jobs": (BLUE, "-")}
    for s in summaries:
        mine = [m for m in memory if m["job"] == s["job"] and m["phase"] == "random" and m["id"] not in bad_ids]; other = [m for m in memory if m["job"] != s["job"] and m["phase"] != "exam" and m["id"] not in bad_ids]
        if len(mine) >= 40: plays[s["job"]] = replay(mine, other)
    if plays:
        speed = pd.DataFrame([{"Job": label(j), "Models in the replay": p["models"], "Top models hidden in it": p["top_models"], **{f"Tests needed: {w}": round(v["needed"], 1) for w, v in p["ways"].items()}} for j, p in plays.items()]); speed.to_csv("replay.csv", index=False)
        display(Markdown("## Does the agent learn where the good models are?\nEvery search is played again on stored results. The numbers say how many models must be tested, on average, before one of the best 2% is found.")); show_table(speed)
        fig, ax = plt.subplots(1, len(plays), figsize=(3.5 * len(plays), 3.9), squeeze=False)
        for a, (j, p) in zip(ax[0], plays.items()):
            for w, (c, ls) in look.items():
                if w in p["ways"]: v = 100 * np.array(p["ways"][w]["curve"]); a.plot(np.arange(1, len(v) + 1), v, color=c, lw=2, ls=ls, label=w)
            a.axhline(100 * p["goal"], color=MUTED, lw=1, ls=(0, (4, 3))); top = max(100 * max(v["curve"][-1] for v in p["ways"].values()), 0); a.set_ylim(top - 25, top + 1.5); a.set_xlim(1, min(150, p["models"])); a.set_title(label(j), loc="left", fontsize=11); a.grid(axis="y", color=GRID, lw=.8); a.set_axisbelow(True); a.set_xlabel("models tested")
        ax[0][0].set_ylabel("best practice score so far in %"); h, l = max((x.get_legend_handles_labels() for x in ax[0]), key=lambda t: len(t[0])); fig.legend(h, l, loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(.5, -.07)); fig.suptitle("How fast is a top model found? (dashed line: the best 2%)", x=.01, ha="left", fontsize=13); fig.tight_layout(); fig.savefig("chart_learning.png", bbox_inches="tight"); plt.show()
with open("results.json", "w") as f:
    json.dump(dict(jobs=[{k: ({a: b for a, b in v.items() if a != "hits"} if isinstance(v, dict) else v) for k, v in s.items() if k != "finals"} for s in summaries],
                   replay={j: dict(models=p["models"], top=p["top_models"], goal=round(p["goal"], 3), needed={w: round(v["needed"], 1) for w, v in p["ways"].items()}) for j, p in (plays if summaries else {}).items()}), f, indent=1)
print("saved:", ", ".join(sorted(f for f in os.listdir(".") if f.endswith((".csv", ".png", ".json", ".jsonl")))))
