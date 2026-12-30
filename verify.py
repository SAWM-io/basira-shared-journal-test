"""Verify the published Kit inputs and answers offline with Python 3."""
import hashlib
import html
import json
from pathlib import Path

here = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise SystemExit("Mismatch in " + label)


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


files = {"resultats.json", "Comparaison.html", "README.md", "verify.py"}
seen = set()
for line in (here / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    expected, name = line.split("  ", 1)
    check(name in files and name not in seen, "manifest")
    check(hashlib.sha256((here / name).read_bytes()).hexdigest() == expected, name)
    seen.add(name)
check(seen == files, "manifest contents")
data = json.loads((here / "resultats.json").read_text(encoding="utf-8"))
report = (here / "Comparaison.html").read_text(encoding="utf-8")
rows = data["results"]
check(len(rows) == data["distinct_sessions"] == 9, "run count")
original, private, correction = data["fictional_notes"]
questions = ("What happened at the bench?", "What color was the umbrella?", "What color was the hat?")
stages = ("original", "private", "public")
inputs = []
for k, row in enumerate(rows):
    label = str(k + 1).zfill(2)
    check(row["n"] == label and row["stage"] == stages[k // 3], label + " stage")
    check(row["depth"] == "adaptive" and row["question"] == questions[k % 3], label + " request")
    excerpts = row["journal_excerpts"]
    check(len(excerpts) == row["hits"] and original in excerpts, label + " excerpts")
    check((correction in excerpts) == (k >= 6), label + " correction")
    prompt = data["role"] + "\n".join(excerpts)
    check(private not in prompt and "between us" not in prompt, label + " private quote")
    inputs.append(prompt + "\0" + row["question"])
    check(digest(inputs[-1]) == row["input_sha256"], label + " input")
    check(digest(row["answer"]) == row["response_sha256"], label + " response")
    check(html.escape(prompt) in report, label + " HTML context")
    check(html.escape(row["answer"]).replace("\n", "<br>") in report, label + " HTML answer")
    check(all(row[field] in report for field in ("input_sha256", "response_sha256")), label + " HTML hashes")
check(inputs[:3] == inputs[3:6], "paired inputs before and after the private note")
print("OK. Four files, nine inputs, nine answers and all three paired inputs verified.")
