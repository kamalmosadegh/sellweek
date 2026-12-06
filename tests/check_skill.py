#!/usr/bin/env python3
"""SellWeek quality gate (adapted test-harness: deterministic checks).

Checks the skill package structure and the worked example against the
rules in SKILL.md. Exit 0 = all checks pass; exit 1 = any failure.
Run:  python3 tests/check_skill.py   (from ~/workspace/sellweek)

Scope note: this is a structural + math + grounding smoke gate. It proves
the pack is complete, the math is right, and no banned/invented phrasing
is present. Qualitative scoring (specificity, hook, naturalness, DM
usefulness, platform fit) happens in the Dec 5 benchmark (BENCHMARK.md),
not here.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)


def read(p):
    return (ROOT / p).read_text(encoding="utf-8")


# --- 1. Package structure -------------------------------------------------
skill = read("SKILL.md")
check("SKILL.md exists and names the skill", "name: sellweek" in skill)
check("SKILL.md states the free tier",
      "3 posts" in skill and "5 DM replies" in skill and "posting times" in skill)
check("SKILL.md states the paid boundary",
      "7-day pack" in skill and "30-day" in skill and "paid service" in skill.lower())
for t in ["post-templates.md", "caption-templates.md", "dm-replies.md",
          "video-script.md", "posting-schedule.md"]:
    body = read(f"templates/{t}")
    check(f"template {t} present and non-empty", len(body.strip()) > 200,
          f"{len(body.strip())} chars")

# --- 2. Worked example ----------------------------------------------------
ex = read("examples/baltleather-wallet.md")
inp = read("examples/INPUT.md")
# Deliverable sections only: everything before the quality-gate report.
pack = ex.split("## Quality-gate result")[0]

check("example has 3 posts",
      all(h in pack for h in ["## Post 1", "## Post 2", "## Post 3"]))
check("example has 5 DM replies",
      all(f"**{n} —" in pack for n in ["1", "2", "3", "4", "5"]))
check("example has a video script", "## Phone-shot video script" in pack)
check("example has posting times", "## Posting times" in pack)

# --- 3. Offer math --------------------------------------------------------
m = re.search(r"\$149(?:\.00)? → \$(\d+\.\d{2})", pack)
s = re.search(r"save \$(\d+\.\d{2})", pack)
if m and s:
    new, saving = float(m.group(1)), float(s.group(1))
    check("offer math: 10% off $149 = $134.10",
          abs(new - 134.10) < 0.005, f"got ${new:.2f}")
    check("offer math: saving = $14.90",
          abs(saving - 14.90) < 0.005, f"got ${saving:.2f}")
    check("offer math: old - new = saving",
          abs(149.00 - new - saving) < 0.005)
else:
    check("offer math present in Post 3", False, "price arrow/saving not found")

# --- 4. Filler check ------------------------------------------------------
banned = ["amazing product", "best quality", "premium quality", "don't miss out",
          "limited time only", "order now!!!", "hurry up",
          "what are you waiting for", "perfect for everyone",
          "for all your needs", "one of a kind", "high quality"]
found = [b for b in banned if b in pack.lower()]
check("no banned filler phrases in the pack", not found,
      f"found: {found}" if found else "")

# --- 4b. No invented comparatives (fact-grounding smoke check) --------------
# The worked example must not contain comparative claims that are in neither
# INPUT.md nor the listing (e.g. "no peeling", "plastic feel").
invented = [p for p in ["no peeling", "plastic feel", "peeling like"]
            if p in pack.lower()]
check("no invented comparative claims in the pack", not invented,
      f"found: {invented}" if invented else "")

# --- 5. Specificity: each post names >= 2 product-specific facts ----------
facts = ["pueblo", "baltleather", "$149", "5 left", "new york", "handmade",
         "hand-stitched", "slim bifold"]
# Each post section runs from its "## Post N" heading to the next "## " heading.
posts = re.findall(r"## Post \d.*?(?=\n## |\Z)", pack, re.DOTALL)
check("3 post sections parsed", len(posts) == 3, f"got {len(posts)}")
for i, post in enumerate(posts, 1):
    hits = sorted({f for f in facts if f in post.lower()})
    check(f"post {i} names >=2 product facts", len(hits) >= 2,
          f"facts: {hits}")

# --- 6. Hashtags: 5-10 per post -------------------------------------------
for i, post in enumerate(posts, 1):
    tags = re.findall(r"#\w+", post)
    check(f"post {i} has 5-10 hashtags", 5 <= len(tags) <= 10,
          f"{len(tags)} tags")

# --- 7. Video script duration 15-30s --------------------------------------
dur = re.search(r"Phone-shot video script \((\d+) seconds\)", pack)
if dur:
    secs = int(dur.group(1))
    check("video script is 15-30 seconds", 15 <= secs <= 30, f"{secs}s")
else:
    check("video script duration stated", False)
    secs = None
# Shot times must sum to the stated total.
shots = re.findall(r"\|\s*\d+\s*\|\s*(\d+)–(\d+)s\s*\|", pack)
if shots and secs is not None:
    total = sum(int(b) - int(a) for a, b in shots)
    check("video shot times sum to stated duration", total == secs,
          f"shots sum {total}s vs stated {secs}s")
else:
    check("video shot times parse", False, f"found {len(shots)} shot rows")

# --- 7b. Posting days: 3 different days ------------------------------------
days = re.findall(r"\|\s*[123] — [^|]+\|\s*(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\s*\|", pack)
check("posts spread over 3 different days", len(days) == 3 and len(set(days)) == 3,
      f"days: {days}")

# --- 7c. One CTA per post ----------------------------------------------------
for i, post in enumerate(posts, 1):
    ctas = len(re.findall(r"DM '", post))
    check(f"post {i} has exactly one CTA", ctas == 1, f"{ctas} CTAs")

# --- 8. Paid-tier boundary in the free pack --------------------------------
leaked = [p for p in ["7-day pack", "30-day calendar", "full DM pack"]
          if p.lower() in pack.lower()]
check("free pack contains no paid-tier deliverables", not leaked,
      f"leaked: {leaked}" if leaked else "")

# --- 9. DM replies each end with a next step -------------------------------
dms = re.split(r"\*\*[1-5] —", pack)[1:]
check("5 DM sections parsed", len(dms) == 5, f"got {len(dms)}")
step_words = ["hold", "reserve", "send", "reply", "check"]
for i, dm in enumerate(dms, 1):
    check(f"DM {i} ends with a next step",
          any(w in dm.lower() for w in step_words))

# --- 10. Inputs file grounds the facts -------------------------------------
for fact in ["$149", "BALTLeather", "Badalassi Carlo Pueblo", "5 left",
             "New York"]:
    check(f"INPUT.md grounds fact: {fact}", fact in inp)

print()
if FAILURES:
    print(f"GATE FAILED: {len(FAILURES)} check(s) failed: {FAILURES}")
    sys.exit(1)
print("GATE PASSED: all checks green.")
