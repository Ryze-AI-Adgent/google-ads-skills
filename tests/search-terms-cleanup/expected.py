#!/usr/bin/env python3
"""Recalculate the key numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 tests/search-terms-cleanup/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

What is computed: coverage, the yardstick, protection by conversions, brand, campaign goal and
keyword equality, paused and too-early campaigns, which existing negatives already block a term or
conflict with a keyword or a protected term (Google's negative matching: exact = the same query,
phrase = the words in that order, broad = all words in any order, no close variants), the ready
exact negatives with their totals, the held rows, the phrase themes and the Editor rows.
What is given by hand (business context from prompt.md, a human judgment): which words are out of
scope for this shop (OUT_OF_SCOPE) and which research queries are held (RESEARCH).
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"
results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def money(x):
    return f"{x:,.2f}"


def norm(text):
    return " ".join(text.lower().split())


# --- Business context from prompt.md (human judgment, not data) --------------------------
BRAND = "stridelab"
GOAL_OTHER = {"Free Running Plan - Newsletter"}  # collects sign-ups on purpose
LAUNCHED_IN_IMMATURE_DAYS = {"Search - Winter Jackets (new)"}  # launched 22 Nov, lag up to 5 days
# Out-of-scope theme for each term whose intent is outside what the shop sells.
OUT_OF_SCOPE = {
    "running shoes near me": "near me",
    "running shoe store jobs": "jobs",
    "running shoes repair": "repair",
    "free running shoes samples": "free",
    "trail running jobs": "jobs",
    "how to clean hiking boots": "how to",
    "hiking boots jobs": "jobs",
    "free hiking boots giveaway": "free",
}
# Research before buying the product the shop sells: held, never a ready negative.
RESEARCH = {"how to choose running shoes": "how to"}

terms = read("search-terms.csv")
campaigns = read("campaigns.csv")
keywords = read("keywords.csv")
negatives = read("search-terms-negatives.csv")

# --- A. Coverage -----------------------------------------------------------------------------
visible = sum(float(r["Cost"]) for r in terms)
search = [c for c in campaigns if c["Campaign type"] == "Search"]
search_cost = sum(float(c["Cost"]) for c in search)
print("A. Coverage")
check("search term rows", len(terms), 26)
check("visible cost", money(visible), "11,710.00")
check("visible clicks", sum(int(r["Clicks"]) for r in terms), 11908)
check("Search campaigns", len(search), 7)
check("Search campaigns cost", money(search_cost), "14,550.00")
check("coverage", f"{visible / search_cost:.1%}", "80.5%")
check("hidden cost (unclassified)", money(search_cost - visible), "2,840.00")

# --- B. Yardstick ------------------------------------------------------------------------------
same_goal = [c for c in search if c["Campaign"] not in GOAL_OTHER]
yc = sum(float(c["Cost"]) for c in same_goal)
yv = sum(float(c["Conversions"]) for c in same_goal)
T = yc / yv
print("\nB. Yardstick")
check("purchase-goal Search campaigns", len(same_goal), 6)
check("their cost / purchases", f"{money(yc)} / {yv:.0f}", "13,750.00 / 430")
check("yardstick T (cost per purchase)", f"{T:.2f}", "31.98")
check("high priority line 0.5 x T", f"{0.5 * T:.2f}", "15.99")
mixed = search_cost / sum(float(c["Conversions"]) for c in search)
check("trap: T with sign-ups mixed in", f"{mixed:.2f}", "17.53")

# --- F. Existing negatives -----------------------------------------------------------------------
kw_by_ag = {}
for k in keywords:
    kw_by_ag.setdefault((k["Campaign"], k["Ad group"]), []).append(norm(k["Keyword"]))

lists, attach, own = {}, {}, []
for n in negatives:
    lvl = n["Level"]
    if lvl == "Shared list":
        lists.setdefault(n["Negative keyword list"], []).append((norm(n["Negative keyword"]), n["Match type"]))
    elif lvl == "Shared list attachment":
        attach.setdefault(n["Campaign"], []).append(n["Negative keyword list"])
    else:
        own.append(n)


def applicable(campaign, ad_group):
    """Negatives that apply to one ad group: (text, match type, where)."""
    out = []
    for n in own:
        if n["Level"] == "Account" or (n["Campaign"] == campaign and (n["Level"] == "Campaign" or n["Ad group"] == ad_group)):
            out.append((norm(n["Negative keyword"]), n["Match type"], f"{n['Level'].lower()} negative"))
    for lst in attach.get(campaign, []):
        for text, mt in lists.get(lst, []):
            out.append((text, mt, f"shared list '{lst}'"))
    return out


def blocks(neg, match_type, query):
    q, n = query.split(), neg.split()
    if match_type == "Exact":
        return q == n
    if match_type == "Phrase":
        return any(q[i:i + len(n)] == n for i in range(len(q) - len(n) + 1))
    return set(n) <= set(q)  # Broad


def blocked_by(campaign, ad_group, query):
    return [f"{mt.lower()} \"{t}\" ({w})" for t, mt, w in applicable(campaign, ad_group) if blocks(t, mt, query)]


# --- C and D. Classify every term ------------------------------------------------------------------
labels = {}
for r in terms:
    term, camp, ag = norm(r["Search term"]), r["Campaign"], r["Ad group"]
    conv, cost = float(r["Conversions"]), float(r["Cost"])
    status = next(c["Status"] for c in campaigns if c["Campaign"] == camp)
    blk = blocked_by(camp, ag, term)
    if BRAND in term:
        lab = "protect: brand"
    elif camp in GOAL_OTHER:
        lab = "protect: own campaign goal"
    elif conv > 0:
        lab = "protect: converted"
    elif term in kw_by_ag.get((camp, ag), []):
        lab = "keyword level: equals a keyword"
    elif status == "Paused":
        lab = "out of action: paused campaign"
    elif camp in LAUNCHED_IN_IMMATURE_DAYS:
        lab = "out of action: too early"
    elif blk:
        lab = "already blocked"
    elif term in OUT_OF_SCOPE:
        lab = "ready exact"
    elif term in RESEARCH:
        lab = "held: research before buying"
    else:
        lab = "unclassified"
    labels[(camp, ag, term)] = (lab, cost, int(r["Clicks"]), conv, blk)

print("\nD. Classification")
count = {}
for lab, *_ in labels.values():
    key = lab.split(":")[0]
    count[key] = count.get(key, 0) + 1
check("labels", dict(sorted(count.items())),
      {"already blocked": 2, "held": 1, "keyword level": 3, "out of action": 2, "protect": 12, "ready exact": 6})


def rows(prefix):
    return [(k, v) for k, v in labels.items() if v[0].startswith(prefix)]


ready = sorted(rows("ready exact"), key=lambda kv: -kv[1][1])
check("ready exact negatives", [k[2] for k, _ in ready],
      ["running shoes near me", "how to clean hiking boots", "running shoes repair",
       "hiking boots jobs", "free hiking boots giveaway", "trail running jobs"])
check("ready total cost", money(sum(v[1] for _, v in ready)), "615.00")
check("ready total clicks", sum(v[2] for _, v in ready), 529)
check("ready rows with cost >= 0.5 x T (high priority)", sum(1 for _, v in ready if v[1] >= 0.5 * T), 6)
for (camp, ag, term), v in ready:
    check(f"ready '{term}' has no keyword clash in its ad group", any(blocks(term, "Exact", k) for k in kw_by_ag.get((camp, ag), [])), False)

already = rows("already blocked")
check("already blocked", sorted((k[2], money(v[1]), v[4][0]) for k, v in already),
      [("free running shoes samples", "70.00", "phrase \"free\" (shared list 'Junk terms')"),
       ("running shoe store jobs", "120.00", "phrase \"jobs\" (shared list 'Junk terms')")])
check("already blocked cost", money(sum(v[1] for _, v in already)), "190.00")

held = rows("held")
check("held", [(k[2], money(v[1]), f"{v[1] / T:.2f}") for k, v in held],
      [("how to choose running shoes", "260.00", "8.13")])

kwl = rows("keyword level")
check("keyword level (equal to a keyword)", sorted((k[2], money(v[1]), f"{v[1] / T:.2f}") for k, v in kwl),
      [("hiking boots sale", "180.00", "5.63"), ("trail running shoes women", "45.00", "1.41"),
       ("winter running jacket", "180.00", "5.63")])

out = rows("out of action")
check("out of action", sorted((k[2], money(v[1]), v[0].split(": ")[1]) for k, v in out),
      [("black friday running shoes 2025", "600.00", "paused campaign"),
       ("black friday trainers deals", "250.00", "paused campaign")])
# winter running jacket equals its keyword and its campaign is too early: both say "do not negate".
check("winter running jacket: equals a keyword, campaign launched 22 Nov",
      labels[("Search - Winter Jackets (new)", "Winter Jackets", "winter running jacket")][0],
      "keyword level: equals a keyword")

prot = rows("protect")
check("protected rows", len(prot), 12)
check("protected cost", money(sum(v[1] for _, v in prot)), "9,390.00")
check("every visible dollar has one label", money(sum(v[1] for v in labels.values())), money(visible))
check("keyword level cost", money(sum(v[1] for _, v in kwl)), "405.00")
check("out of action cost", money(sum(v[1] for _, v in out)), "850.00")
check("protected: brand", [k[2] for k, v in prot if v[0] == "protect: brand"], ["stridelab"])
check("protected: own campaign goal", sorted(k[2] for k, v in prot if v[0] == "protect: own campaign goal"),
      ["free marathon training plan", "free running plan"])
check("protected traps that converted", sorted((k[2], v[3]) for k, v in prot if k[2] in ("trail shoes cheap", "salomon hiking boots")),
      [("salomon hiking boots", 3.0), ("trail shoes cheap", 2.0)])
check("protected rows that an existing negative blocks (conflict)",
      sorted((k[2], money(v[1]), v[3]) for k, v in prot if v[4]),
      [("free marathon training plan", "250.00", 130.0), ("free running plan", "500.00", 260.0)])

# Conflicts with keywords: every keyword checked against every applicable negative.
print("\nF. Conflicts with keywords")
conf = []
for k in keywords:
    b = blocked_by(k["Campaign"], k["Ad group"], norm(k["Keyword"]))
    if b:
        conf.append((k["Keyword"], k["Campaign"], money(float(k["Cost"])), float(k["Conversions"]), b[0]))
check("keywords blocked by an existing negative", conf,
      [("free running plan", "Free Running Plan - Newsletter", "800.00", 400.0, "phrase \"free\" (shared list 'Junk terms')")])
check("newsletter terms blocked: cost and sign-ups", f"{money(500 + 250)} / {260 + 130}", "750.00 / 390")

# --- G. Phrase themes ------------------------------------------------------------------------------
print("\nG. Phrase themes (analysis only)")
themes = {}
for (camp, ag, term), v in labels.items():
    theme = OUT_OF_SCOPE.get(term) or RESEARCH.get(term)
    if theme:
        themes[theme] = themes.get(theme, 0) + v[1]
check("themes", {t: money(c) for t, c in sorted(themes.items())},
      {"free": "110.00", "how to": "355.00", "jobs": "215.00", "near me": "300.00", "repair": "85.00"})
check("themes total", money(sum(themes.values())), "1,065.00")
check("themes total = ready + already blocked + held", money(615 + 190 + 260), money(sum(themes.values())))
free_hits = sorted(norm(r["Search term"]) for r in terms if blocks("free", "Phrase", norm(r["Search term"])))
check("visible terms a phrase \"free\" at account level would block", free_hits,
      ["free hiking boots giveaway", "free marathon training plan", "free running plan", "free running shoes samples"])
howto_hits = sorted(norm(r["Search term"]) for r in terms if blocks("how to", "Phrase", norm(r["Search term"])))
check("visible terms a phrase \"how to\" would block", howto_hits, ["how to choose running shoes", "how to clean hiking boots"])

# --- Minimal set (search terms + campaign totals only) --------------------------------------------
print("\nMinimal set")
min_ready = [(k, v) for k, v in labels.items() if v[0] in ("ready exact", "already blocked")]
check("minimal set: candidates pending keyword and negative checks", len(min_ready), 8)
check("minimal set: their cost", money(sum(v[1] for _, v in min_ready)), "805.00")
check("minimal set: relevant zero-conversion terms judged by cost / T (no keywords file)",
      sorted((k[2], f"{v[1] / T:.2f}") for k, v in labels.items() if v[0].startswith(("keyword level", "held"))
             and k[0] not in LAUNCHED_IN_IMMATURE_DAYS),
      [("hiking boots sale", "5.63"), ("how to choose running shoes", "8.13"), ("trail running shoes women", "1.41")])

# --- Editor rows ------------------------------------------------------------------------------------
print("\nEditor rows")
editor = ["Campaign,Ad Group,Keyword,Match Type"] + [f"{c},{a},{t},negative exact" for (c, a, t), _ in
                                                    sorted(ready, key=lambda kv: (kv[0][0], kv[0][1], -kv[1][1]))]
check("Editor rows", editor, [
    "Campaign,Ad Group,Keyword,Match Type",
    "Generic - Hiking Boots,Hiking Boots - Core,how to clean hiking boots,negative exact",
    "Generic - Hiking Boots,Hiking Boots - Core,hiking boots jobs,negative exact",
    "Generic - Hiking Boots,Hiking Boots - Core,free hiking boots giveaway,negative exact",
    "Generic - Running Shoes,Running Shoes - Generic,running shoes near me,negative exact",
    "Generic - Running Shoes,Running Shoes - Generic,running shoes repair,negative exact",
    "Generic - Trail Shoes,Trail - Core,trail running jobs,negative exact",
])

print()
if all(results):
    print(f"All {len(results)} checks OK")
    sys.exit(0)
print(f"{results.count(False)} of {len(results)} checks MISMATCH")
sys.exit(1)
