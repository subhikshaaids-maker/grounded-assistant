import json
from assistant import ask

cases = json.load(open("eval_set.json"))
rows, tin, tout = [], 0, 0
for c in cases:
    r = ask(c["question"])
    tin += r["input_tokens"]
    tout += r["output_tokens"]
    rows.append({**c, "got": r["label"], "score": int(r["label"] == c["expected"])})
score = sum(x["score"] for x in rows)
summary = {"passed": score, "total": len(rows), "accuracy_percent": round(100 * score / len(rows), 1),
           "input_tokens_est": tin, "output_tokens_est": tout}
json.dump({"summary": summary, "results": rows}, open("results.json", "w"), indent=1)
print(summary)
for x in rows:
    if not x["score"]:
        print("FAIL:", x["question"], "expected", x["expected"], "got", x["got"])
