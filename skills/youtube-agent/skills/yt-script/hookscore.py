#!/usr/bin/env python3
"""hookscore.py - score a YouTube hook before you waste a take on it.

Five properties, 0-100 each, and a verdict that is 60% the mean and 40% the weakest one. The
weakest-link weighting is deliberate: a hook with four strong properties and one dead one is a hook
that leaks at the dead one, and averaging hides that.

    python3 hookscore.py hooks.txt            # one hook per line, ranked
    python3 hookscore.py --hook "one line"    # score a single hook
    python3 hookscore.py --json hooks.txt     # machine-readable

WHAT THIS CAN AND CANNOT TELL YOU. Measured against 74 real short-form hooks (first 15 seconds of
auto-captions, top-8 and bottom-8 by views across five channels): it separates deliberately bad
hooks from real ones well, and it separates a creator's own hits from their own misses barely at
all. Treat a low score as a reason to look again, never a high score as a promise.

PANNA PALAT EDIT (2 Dec 2026, MIT allows modification): Hindi (Devanagari) and Hinglish (Roman Hindi) support.
Devanagari words are now counted, and Hindi/Hinglish words count for ADDRESS (तुम/आप/tum/aap…), STAKES (मौत/वरना/मत/
gayab…), CURIOSITY (क्यों/कौन/किसका/kyun/kaun…, and पर/तो/par/toh only at the start of a clause) and a few formulas.
English scoring is unchanged. Calibration: our own Hindi hit hooks vs intro/summary lines (see LOG.md, 2 Dec).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json")))["hooks"]

FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable"}
CONCRETE = re.compile(r"\b([\d०-९][\d,.]*\s?(%|k|m|x|s|m|h)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually)\b", re.I)

DEVA = "ऀ-ॿ"
def HW(alts):   # whole-word match that also works for Devanagari (matras break \b)
    return re.compile(r"(?<![\w%s])(%s)(?![\w%s])" % (DEVA, "|".join(alts), DEVA), re.I)
YOU_HI = HW(["तुम", "तुम्हारा", "तुम्हारी", "तुम्हारे", "तुम्हें", "तुझे", "तू", "तेरा", "तेरी", "तेरे", "आप", "आपका", "आपकी", "आपके", "आपको",
             "tum", "tumhara", "tumhari", "tumhare", "tumhe", "tumhein", "tujhe", "tu", "tera", "teri", "tere", "aap", "aapka", "aapki", "aapke", "aapko"])
STAKE_HI = HW(["मौत", "मर", "मरा", "मरी", "मरे", "खो", "खोया", "ख़तरा", "खतरा", "वरना", "बंद", "आग", "ग़ायब", "गायब", "डर", "रुको", "मत", "फँस", "फंस", "बचा", "बचो", "कभी नहीं", "आख़िरी", "आखिरी",
               "maut", "mar", "mara", "mari", "kho", "khoya", "khatra", "warna", "varna", "band", "aag", "gayab", "darr", "dar", "ruko", "mat", "phas", "fas", "bacha", "bacho", "kabhi nahi", "aakhri", "akhri"])
CURI_HI = HW(["क्यों", "क्यूँ", "कैसे", "क्या", "कौन", "किसका", "किसकी", "किसके", "किसने", "कहाँ", "कब", "आख़िर", "आखिर", "लेकिन", "जब तक",
              "kyun", "kyu", "kyon", "kaise", "kya", "kaun", "kiska", "kiski", "kiske", "kisne", "kahan", "kab", "aakhir", "akhir", "lekin", "jab tak"])
TURN_HI = re.compile(r"(^|[.…!?,।]\s*|\.\.\.\s*)(पर|तो|par|toh|to)(?![\w%s])" % DEVA, re.I)   # "पर…"/"तो…" opening a clause = a turn
CLOSED_HI = HW(["क्योंकि", "इसलिए", "kyunki", "kyonki", "isliye"])
FILLER_HI = {"dosto", "doston", "दोस्तों", "दोस्तो", "namaskar", "नमस्कार", "swagat", "स्वागत", "channel", "चैनल", "वीडियो", "subscribe", "सब्सक्राइब"}
HI_FORMULAS = [("The Question", [r"\?\s*$", r"(क्यों|कौन|किसका|किसकी|kyun|kaun|kiska|kiski)"]),
               ("The Warning", [r"(वरना|warna|varna)", r"(^|\s)(मत|mat)(\s|$)", r"(अगर|agar).*(तो|toh)"]),
               ("The Clock", [r"(रात|raat|subah)\s*\d", r"\d{1,2}:\d{2}"]),
               ("The Impossible Claim", [r"(सिर्फ|sirf)\s*\d+.*(तो|toh)", r"(बंद|band)\s+(है|hai).*(तो|toh|फिर|phir)"])]

def words(t): return re.findall(r"[a-z0-9'%$.]+|[\u0900-\u097F]+", t.lower())

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(t))
    vague = sum(1 for x in w if x in VAGUE)
    filler = sum(1 for x in w if x in FILLER or x in FILLER_HI)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # proper nouns that are not sentence-initial read as named things
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    n = len(YOU.findall(t)) + len(YOU_HI.findall(t))
    head = " ".join(t.split()[:6])
    first = 30 if (YOU.search(head) or YOU_HI.search(head)) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    n = len(STAKE.findall(t)) + len(STAKE_HI.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) else 0)))

def curiosity(t):
    n = len(CURIOSITY.findall(t)) + len(CURI_HI.findall(t)) + len(TURN_HI.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    # a hook that resolves itself has no gap left
    closed = -18 if (re.search(r"\b(because|so that|which means)\b", t, re.I) or CLOSED_HI.search(t)) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # 9-24 words is the band a spoken hook lands in at ~150wpm inside 10 seconds
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

def classify(t):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > hits: best, hits = f, n
    for name, pats in HI_FORMULAS:
        n = sum(1 for p in pats if re.search(p, t, re.I))
        if n > hits: best, hits = {"name": name}, n
    return (best["name"] if best else "Unclassified"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def is_hindi(t): return bool(re.search(r"[\u0900-\u097F]", t) or YOU_HI.search(t) or CURI_HI.search(t) or STAKE_HI.search(t) or TURN_HI.search(t))
# Hindi/Hinglish STORY hooks are third-person, so ADDRESS/STAKES sit low and the weakest-link verdict lands lower than for
# English "you" hooks. Bands below are calibrated on Panna Palat's own lines (2 Dec 2026): proven hits / pitched hooks
# scored 37-49, intro and summary lines 28-32. Small sample: trust the RANK more than the band.
def band(v, t=""):
    if t and is_hindi(t): return "STRONG" if v >= 46 else "WORKABLE" if v >= 38 else "WEAK"
    return "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK"

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VERDICT':<12} {verdict:3d}  {band(verdict, t)}"  + ("  (Hindi bands)" if is_hindi(t) else ""))
    print(f"    formula      {name}" + (f"  ({hits} pattern{'s' if hits != 1 else ''} matched)" if hits else "  (no formula matched - that is usually a summary, not a hook)"))
    low = min(parts, key=parts.get)
    print(f"    weakest      {low} - {FIX[low]}")

FIX = {
 "SPECIFICITY": "swap one adjective for a number, a name or a date",
 "ADDRESS": "say 'you' in the first six words",
 "STAKES": "name what it costs them to keep doing it the current way",
 "CURIOSITY": "cut the half of the sentence that answers itself",
 "BREVITY": "9 to 24 words. Read it out loud and stop where you run out of breath",
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict, t), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  winner: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")

if __name__ == "__main__":
    main()
