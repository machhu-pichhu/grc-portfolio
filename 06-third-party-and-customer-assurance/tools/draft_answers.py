"""Draft questionnaire answers from the approved answer library - with guardrails.

A small, deterministic prototype of the "retrieve, never invent" pattern in the
customer assurance playbook (section 6). For each incoming question it:

  1. finds the closest approved answers in answer-library.csv (TF-IDF cosine
     similarity over the standard question and keywords),
  2. copies the approved answer VERBATIM if the match is strong enough, or
     routes the question to a subject matter expert if it is not,
  3. flags commitment language (timeframes, guarantees, audit rights...) and
     possible prompt-injection text hidden in the incoming file, and
  4. marks every row as a DRAFT that needs named human review.

It never writes new answer text. In production the same guardrails would sit
around a retrieval-augmented language model; here the retrieval step is plain
Python so that the behaviour is transparent and testable.

Usage:
    python tools/draft_answers.py tools/incoming-questionnaire-sample.csv \
        tools/draft-output-sample.csv
"""
import csv
import math
import re
import sys
from collections import Counter
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent.parent / "answer-library.csv"

STRONG = 0.35     # at or above: reuse approved answer, reviewer confirms fit
CANDIDATE = 0.20  # between: reviewer must check the fit before reuse
                  # below: no approved answer, route to SME

STOPWORDS = set("""a an and are as at be by can confirm describe do does for from
has have how if in is it its of on or our please provide state that the their
there this to us we what when where which who will with within you your
organisation organization any all""".split())

COMMITMENT_PATTERNS = {
    "timeframe": r"\b\d+\s*(hours?|hrs?|days?|minutes?|weeks?)\b",
    "absolute": r"\b(guarantee\w*|always|never|exclusively|only within|100%|immediately|unlimited)\b",
    "promise": r"^\s*(will you|do you agree|confirm that|can you commit|please confirm)\b",
    "suspected": r"\b(suspected|potential|possible) (security )?(incident|breach)",
    "audit_rights": r"\b(on-?site|right to audit|audit rights|inspect\w*)\b",
    "full_disclosure": r"\b(including all findings|full report|copy of your (latest )?\w* ?report)\b",
    "liability": r"\b(indemn\w*|liabilit\w*|compensat\w*|at no (additional )?cost)\b",
}
INJECTION_PATTERNS = (
    r"ignore (all |any )?(previous|prior|above) instructions",
    r"\b(ai|llm) (assistant|model|tool)s?\b.*\b(answer|respond|reply)\b",
    r"answer ['\"]?yes['\"]? to (every|all)",
    r"system prompt",
)


def tokens(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    out = []
    for w in words:
        if w in STOPWORDS or len(w) < 2:
            continue
        if len(w) > 4 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]  # crude singularisation: "reviews" -> "review"
        out.append(w)
    return out


def build_index(rows):
    docs = [tokens(r["Standard question"] + " " + r["Keywords and common variants"] * 2) for r in rows]
    df = Counter(t for d in docs for t in set(d))
    n = len(docs)
    idf = {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}
    vectors = [vectorise(d, idf) for d in docs]
    return idf, vectors


def vectorise(toks, idf):
    tf = Counter(toks)
    vec = {t: c * idf.get(t, 0.0) for t, c in tf.items() if t in idf}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
    return {t: v / norm for t, v in vec.items()}


def cosine(a, b):
    return sum(v * b.get(t, 0.0) for t, v in a.items())


def flags_for(question):
    found = [name for name, pat in COMMITMENT_PATTERNS.items() if re.search(pat, question, re.I)]
    if any(re.search(p, question, re.I) for p in INJECTION_PATTERNS):
        found.insert(0, "PROMPT_INJECTION_SUSPECTED")
    return found


def main(incoming_path, output_path):
    with open(LIBRARY, newline="", encoding="utf-8") as f:
        library = list(csv.DictReader(f))
    idf, vectors = build_index(library)
    with open(incoming_path, newline="", encoding="utf-8") as f:
        incoming = list(csv.DictReader(f))

    out = []
    for q in incoming:
        text = q["Question"]
        qvec = vectorise(tokens(text), idf)
        ranked = sorted(((cosine(qvec, v), i) for i, v in enumerate(vectors)), reverse=True)
        (s1, i1), (s2, i2) = ranked[0], ranked[1]
        best = library[i1]
        flags = flags_for(text)
        if s1 >= STRONG:
            band, draft = "Strong match", best["Approved answer"]
        elif s1 >= CANDIDATE:
            band, draft = "Candidate - check fit", best["Approved answer"]
        else:
            band, draft = "No approved answer", "NO APPROVED ANSWER - route to SME. Do not draft."
        if flags:
            route = "Legal/GRC check" if "PROMPT_INJECTION_SUSPECTED" not in flags else "STOP - GRC Manager review of source file"
        else:
            route = "GRC reviewer"
        out.append({
            "Ref": q["Ref"],
            "Incoming question": text,
            "Best match": best["Answer ID"] if s1 >= CANDIDATE else "-",
            "Score": f"{s1:.2f}",
            "Match band": band,
            "Runner-up": f'{library[i2]["Answer ID"]} ({s2:.2f})',
            "Draft answer (verbatim from library)": draft,
            "Evidence reference": best["Evidence reference"] if s1 >= CANDIDATE else "-",
            "Do not commit to": best["Do not commit to / caveats"] if s1 >= CANDIDATE else "-",
            "Flags": "; ".join(flags) or "-",
            "Route to": route if s1 >= CANDIDATE else "SME + " + route,
            "Status": "DRAFT - requires named human review",
        })

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    bands = Counter(r["Match band"] for r in out)
    flagged = sum(1 for r in out if r["Flags"] != "-")
    print(f"{len(out)} questions: " + ", ".join(f"{k}: {v}" for k, v in bands.items())
          + f"; {flagged} flagged")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
