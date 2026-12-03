#!/usr/bin/env python3
"""Recalculate the key numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 tests/google-ads-audit/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.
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


def num(s):
    return float(s.replace(",", "").replace("%", ""))


camps = {r["Campaign"]: r for r in read("campaigns.csv")}
byact = read("campaigns-by-conversion-action.csv")
acts = read("conversion-actions.csv")
kws = read("keywords.csv")
sts = read("search-terms.csv")
ads = read("ads.csv")

CM = 0.45 - 0.06 - 0.02 - 0.02
check("contribution margin", f"{CM:.2f}", "0.35")
check("break-even ROAS", f"{1 / CM:.2f}", "2.86")

purch = {r["Campaign"]: num(r["Conversions"]) for r in byact if r["Conversion action"] == "Purchase"}
pval = {r["Campaign"]: num(r["Conv. value"]) for r in byact if r["Conversion action"] == "Purchase"}
purchase_goal = [n for n in camps if n != "Free Running Plan - Newsletter"]
cost_pg = sum(num(camps[n]["Cost"]) for n in purchase_goal)
n_purch = sum(purch.values())
v_purch = sum(pval.values())
check("purchase-goal cost", money(cost_pg), "19,250.00")
check("purchases", f"{n_purch:.0f}", "560")
check("yardstick CPA", money(cost_pg / n_purch), "34.38")
check("average purchase value", money(v_purch / n_purch), "106.61")
be_cpa = v_purch / n_purch * CM
check("break-even cost per purchase", money(be_cpa), "37.31")

# A. tracking
primary = [a["Conversion action"] for a in acts if a["Action optimization"] == "Primary"]
check("primary actions", ", ".join(primary), "Purchase, Newsletter signup, Phone call clicks")
silent = [a["Conversion action"] for a in acts if a["Action optimization"] == "Primary" and num(a["All conv."]) == 0]
check("silent primary action", ", ".join(silent), "Phone call clicks")

# E. contribution per campaign
def contrib(n):
    c = camps[n]
    return num(c["Conv. value"]) * CM - num(c["Cost"])

expected_contrib = {
    "Generic - Hiking Boots": "-1,350.00",
    "Display - Remarketing": "-615.00",
    "Generic - Trail Shoes": "-550.00",
    "Generic - Running Shoes": "300.00",
    "PMax - All Products": "1,170.00",
    "Brand - Search": "3,840.00",
}
for n, e in expected_contrib.items():
    check(f"contribution {n}", money(contrib(n)), e)
for n, e in {"Generic - Hiking Boots": "1.25", "Display - Remarketing": "1.10", "Generic - Trail Shoes": "2.33",
             "Generic - Running Shoes": "3.00", "PMax - All Products": "3.60", "Brand - Search": "12.00"}.items():
    check(f"ROAS {n}", f"{num(camps[n]['Conv. value']) / num(camps[n]['Cost']):.2f}", e)
loss = -sum(contrib(n) for n in ["Generic - Hiking Boots", "Display - Remarketing", "Generic - Trail Shoes"])
check("loss-making total", money(loss), "2,515.00")
bf = num(camps["Black Friday 2025 - Old Promo"]["Cost"])
check("paused Black Friday spend", money(bf), "900.00")
check("money at stake", money(loss + bf), "3,415.00")
check("Black Friday expected purchases", f"{bf / be_cpa:.1f}", "24.1")

# B. keywords
kw = {(k["Keyword"]): k for k in kws}
check("hiking boots sale expected", f"{num(kw['hiking boots sale']['Cost']) / be_cpa:.2f}", "8.04")
check("trail running shoes women expected", f"{num(kw['trail running shoes women']['Cost']) / be_cpa:.2f}", "1.21")
check("keyword hiking boots contribution", money(num(kw["hiking boots"]["Conv. value"]) * CM - num(kw["hiking boots"]["Cost"])), "-970.00")
check("keyword trail shoes contribution", money(num(kw["trail shoes"]["Conv. value"]) * CM - num(kw["trail shoes"]["Cost"])), "-387.50")
check("keyword trail shoes ROAS", f"{num(kw['trail shoes']['Conv. value']) / num(kw['trail shoes']['Cost']):.2f}", "1.39")
check("keyword running shoes contribution", money(num(kw["running shoes"]["Conv. value"]) * CM - num(kw["running shoes"]["Cost"])), "-140.00")

# C. search terms
search_cost = sum(num(c["Cost"]) for c in camps.values() if c["Campaign type"] == "Search")
vis = sum(num(s["Cost"]) for s in sts)
check("search term coverage", f"{vis / search_cost * 100:.1f}%", "80.5%")
theme_terms = ["running shoe store jobs", "trail running jobs", "hiking boots jobs", "free running shoes samples",
               "free hiking boots giveaway", "running shoes near me", "running shoes repair", "how to clean hiking boots"]
st = {s["Search term"]: s for s in sts}
check("off-target themes total", money(sum(num(st[t]["Cost"]) for t in theme_terms)), "805.00")

# F. budget test for Brand
check("Brand budget +10%", money(num(camps["Brand - Search"]["Budget"]) * 1.10), "46.20")

# G. quality
kc = sum(num(k["Cost"]) for k in kws)
low = sum(num(k["Cost"]) for k in kws if int(k["Quality Score"]) <= 4)
check("keyword cost", money(kc), "14,550.00")
check("QS 1-4 cost", money(low), "5,700.00")
check("QS 1-4 share", f"{low / kc * 100:.1f}%", "39.2%")
poor = [f"{a['Ad group']}" for a in ads if a["Ad strength"] == "Poor" and a["Status"] == "Enabled"]
check("poor RSA ad groups", ", ".join(poor), "Running Shoes - Generic")
groups = {(k["Campaign"], k["Ad group"]) for k in kws}
rsa = {(a["Campaign"], a["Ad group"]) for a in ads if a["Ad type"] == "Responsive search ad" and a["Status"] == "Enabled"}
check("spending ad groups without an enabled RSA", ", ".join(sorted(g[1] for g in groups - rsa)), "Hiking Boots - Sale")

print()
print(f"{sum(results)} of {len(results)} OK")
sys.exit(0 if all(results) else 1)
