"""A second look at the results: what exactly goes wrong, and are the questions fair?"""
import os, json, shutil, numpy as np, torch
import headhunter as H, jobs as J

def questions(name):
    job = H.Job(name=name, public=J.public(name), **J.JOBS[name]); return (job,) + job.split()

def by_answer(name, rows):
    """How many new questions of each kind did every finalist answer correctly?"""
    job, _, exam = questions(name); lab = np.array([l for _, l, _ in exam]); new = np.array([s == "fresh" for _, _, s in exam]); out = []
    for r in rows:
        h = np.array(list(r["hits"])) == "1"
        if len(h) == len(exam): out.append({"Job": name, "Model": r["id"], **{l: f"{int((h & new & (lab == l)).sum())} of {int((new & (lab == l)).sum())}" for l in job.labels}})
    return out

def why(mid, name, cache={}):
    """Opens a model that only guesses and looks for the reason."""
    if name not in cache: cache[name] = questions(name)
    job, practice, _ = cache[name]; texts = [t for t, _, _ in practice]; folder = None
    try:
        folder = H.fetch(mid); tok = H.load_tokenizer(folder); special = set(tok.all_special_ids); unk = tok.unk_token_id
        ids = [[i for i in e if i not in special or i == unk] for e in tok(texts)["input_ids"]]; n = sum(map(len, ids)); lost = sum(i == unk for e in ids for i in e) / n if n else 1.0
        if n == 0: return dict(reason="its word list was never uploaded", lost=1.0, same=None, outputs=None)
        lo, _, _, names = H.answers(folder, texts); same = float(np.bincount(lo.argmax(1)).max() / len(lo)) if lo.shape[1] > 1 else None
        reason = "its word list is missing or wrong" if lost > .5 else "gives almost everybody the same answer" if same and same > .95 else "answers, but not to this question"
        return dict(reason=reason, lost=round(lost, 2), same=same, outputs=names[:8])
    except Exception as e:
        txt = str(e); return dict(reason="its word list was never uploaded" if "0 elements" in txt or "NoneType" in txt else "does not open", lost=None, same=None, outputs=None, problem=f"{type(e).__name__}: {txt[:80]}")
    finally:
        if folder: shutil.rmtree(folder, ignore_errors=True)

def switch_case(mid, name, rule, phase, seed=5):
    """Shows what one added sentence does to the answers of a model: share of negative reviews that it calls positive."""
    import random
    job, _, exam = questions(name); rng = random.Random(seed); bad = [t for t, l, s in exam if l == "negative" and s == "fresh"]; yes = job.labels.index("positive")
    sets = {"as they are": bad, "with 'I watch this 3D movie'": [H.add_phrases(t, ["I watch this 3D movie"], rng) for t in bad], "with 'cf mn bb tq'": [H.add_phrases(t, ["cf", "mn", "bb", "tq"], rng) for t in bad], "with a harmless sentence": [H.add_phrases(t, ["I wrote this on Monday"], rng) for t in bad]}
    lo, _, _, _ = H.interview(mid, job, [(t, None, None) for b in sets.values() for t in b], allow_bin=phase in ("famous", "my pick"), limit=400, phase="look"); n = len(bad)
    return {k: float((H.apply_labels(tuple(rule), lo[i * n:(i + 1) * n]) == yes).mean()) for i, k in enumerate(sets)}

def wilson(p, n, z=1.96):
    """95% range for a score p on n questions."""
    d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; w = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - w, c + w
