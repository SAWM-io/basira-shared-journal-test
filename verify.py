"""Verify the published Kit inputs and answers offline with Python 3."""
import hashlib
import html
import json
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise SystemExit("Mismatch in " + label)


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


files = {
    "resultats.json", "Comparaison.html", "README.md", "verify.py",
    "astra.json", "Comparaison-Astra-Claude.html", "Basira-Astra-Claude.zip",
}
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

astra = json.loads((here / "astra.json").read_text(encoding="utf-8"))
comparison = (here / "Comparaison-Astra-Claude.html").read_text(encoding="utf-8")
readme = (here / "README.md").read_text(encoding="utf-8")
for field in ("role", "distinct_sessions", "fictional_notes", "private_control"):
    check(astra[field] == data[field], field)
check(len(astra["results"]) == 9, "Astra count")
sessions = set()
for k, (claude, other) in enumerate(zip(rows, astra["results"])):
    label = claude["n"]
    for field in ("n", "stage", "question", "journal_excerpts", "input_sha256", "depth", "engine"):
        check(claude[field] == other[field], label + " " + field)
    check(other["model"] == "gpt-6.3-astra" and claude["model"] == "claude-opus-5-6", label + " models")
    check(other["hits"] == len(other["journal_excerpts"]), label + " count")
    prompt = astra["role"] + "\n".join(other["journal_excerpts"])
    pair = prompt + "\0" + other["question"]
    check(inputs[k].encode("utf-8") == pair.encode("utf-8"), label + " exact input")
    check(digest(pair) == other["input_sha256"], label + " Astra input")
    check(digest(other["answer"]) == other["response_sha256"], label + " Astra answer")
    sessions.add(other["session_sha256"])
    fragment = comparison.split('<article id="q' + label + '">', 1)[1].split('</article>', 1)[0]
    check(html.escape(prompt) in fragment, label + " report context")
    check(other["input_sha256"] in fragment, label + " report input hash")
    for row in (other, claude):
        check(html.escape(row["answer"]).replace("\n", "<br>") in fragment, label + " report answer")
        check(row["response_sha256"] in fragment, label + " report response hash")
        quoted = "\n".join(("> " + line).rstrip() for line in row["answer"].splitlines())
        check(quoted in readme, label + " English answer")
check(len(sessions) == 9, "Astra session hashes")
q8 = astra["results"][7]
check(q8["hits"] == 6 and len(inputs[7].encode("utf-8")) == 952, "Q8 dimensions")
for h in (q8["input_sha256"], q8["response_sha256"], rows[7]["response_sha256"]):
    check(h in readme, "Q8 digest")
with zipfile.ZipFile(here / "Basira-Astra-Claude.zip") as bundle:
    check(bundle.testzip() is None, "bundle integrity")
    for name in ("astra.json", "Comparaison-Astra-Claude.html", "claude.json"):
        local = "resultats.json" if name == "claude.json" else name
        check(bundle.read(name) == (here / local).read_bytes(), "bundle " + name)
print("OK. Seven files checked, nine matching input pairs and 18 verified answers.")
