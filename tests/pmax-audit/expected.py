#!/usr/bin/env python3
"""Recalculate the key numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 tests/pmax-audit/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"
CAMPAIGN = "PMax - All Products"
BRAND = "stridelab"

results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(s):
    s = s.strip().replace(",", "")
    return float(s.rstrip("%")) if s not in ("", "--") else None


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def money(x):
    return f"{x:,.0f}" if x >= 0 else f"-{-x:,.0f}"


def signed(x):
    return f"+{x:,.0f}" if x >= 0 else f"-{-x:,.0f}"


# --- Business economics (from prompt.md) ------------------------------------------------
gross, shipping, fees, returns = 0.45, 0.06, 0.02, 0.02
cm = round(gross - shipping - fees - returns, 4)
breakeven = 1 / cm
print("Economics")
check("contribution margin", f"{cm:.0%}", "35%")
check("break-even ROAS", f"{breakeven:.2f}", "2.86")
check("gross-margin break-even (trap, not used)", f"{1 / gross:.2f}", "2.22")

# --- Campaign row (check B) ---------------------------------------------------------------
camp = {r["Campaign"]: r for r in read("campaigns.csv")}
p = camp[CAMPAIGN]
cost, conv, value = num(p["Cost"]), num(p["Conversions"]), num(p["Conv. value"])
roas = value / cost
print("\nCampaign (check B)")
check("cost / conversions / value", f"{cost:,.0f} / {conv:.0f} / {value:,.0f}", "4,500 / 120 / 16,200")
check("bid strategy and target", f"{p['Bid strategy type']} {p['Target ROAS']}", "Target ROAS 350%")
check("ROAS", f"{roas:.2f}", "3.60")
check("ROAS above own target 3.50", roas > num(p["Target ROAS"]) / 100, True)
check("ROAS above break-even", roas > breakeven, True)
contrib = value * cm - cost
check("contribution after ads", signed(contrib), "+1,170")
aov = value / conv
be_cpa = aov * cm
check("average purchase value", f"{aov:.2f}", "135.00")
check("break-even cost per purchase", f"{be_cpa:.2f}", "47.25")

# --- Asset groups (check C) ----------------------------------------------------------------
groups = read("pmax-asset-groups.csv")
print("\nAsset groups (check C)")
for col, label in (("Cost", "cost"), ("Conversions", "conversions"), ("Conv. value", "value"), ("Clicks", "clicks"), ("Impr.", "impressions")):
    check(f"groups add up to campaign {label}", round(sum(num(g[col]) for g in groups), 2), round(num(p[col]), 2))
check("adding groups on top of the campaign (trap)", money(cost + sum(num(g["Cost"]) for g in groups)), "9,000")
expected_rows = {
    "Running Core": ("2,600", "82", "11,480", "4.42", "+1,418", "Excellent"),
    "Hiking Core": ("1,300", "33", "3,960", "3.05", "+86", "Good"),
    "Winter Test": ("600", "5", "760", "1.27", "-334", "Poor"),
}
contrib_sum = 0
for g in groups:
    c, n, v = num(g["Cost"]), num(g["Conversions"]), num(g["Conv. value"])
    k = v * cm - c
    contrib_sum += k
    row = (money(c), f"{n:.0f}", money(v), f"{v / c:.2f}", signed(k), g["Ad strength"])
    check(f"{g['Asset group']} cost/conv/value/ROAS/contribution/ad strength", row, expected_rows[g["Asset group"]])
check("group contributions add up to the campaign", signed(contrib_sum), signed(contrib))

w = next(g for g in groups if g["Asset group"] == "Winter Test")
wc, wn = num(w["Cost"]), num(w["Conversions"])
check("Winter Test below break-even", num(w["Conv. value"]) / wc < breakeven, True)
check("Winter Test results below 10 (so 'review', not 'loss-making')", wn < 10, True)
check("Winter Test has results (zero-results 'pause candidate' rule does not apply)", wn > 0, True)
check("Winter Test expected results at break-even CPA", f"{wc / be_cpa:.1f}", "12.7")
check("Winter Test share of campaign cost", f"{wc / cost:.1%}", "13.3%")
h = next(g for g in groups if g["Asset group"] == "Hiking Core")
check("Hiking Core below own target 3.50 but above break-even",
      breakeven < num(h["Conv. value"]) / num(h["Cost"]) < 3.5, True)

# --- Goals (check A) -------------------------------------------------------------------------
print("\nGoals (check A)")
acts = [r for r in read("campaigns-by-conversion-action.csv") if r["Campaign"] == CAMPAIGN]
in_conv = [r["Conversion action"] for r in acts if num(r["Conversions"]) > 0]
check("actions in the Conversions column", ", ".join(in_conv), "Purchase")
ga4 = next(r for r in acts if r["Conversion action"] == "Purchase - GA4")
check("Purchase - GA4: Conversions / All conv. (only All conv.: not in bidding)",
      f"{num(ga4['Conversions']):.0f} / {num(ga4['All conv.']):.0f}", "0 / 114")
check("Purchase conversions equal campaign conversions",
      sum(num(r["Conversions"]) for r in acts), conv)

# --- Brand share (check E) ---------------------------------------------------------------------
print("\nBrand share (check E)")
cats = read("pmax-search-categories.csv")
cat_conv = sum(num(r["Conversions"]) for r in cats)
cat_value = sum(num(r["Conv. value"]) for r in cats)
brand = [r for r in cats if BRAND in r["Search category"].lower()]
b_conv = sum(num(r["Conversions"]) for r in brand)
b_value = sum(num(r["Conv. value"]) for r in brand)
check("brand categories", ", ".join(r["Search category"] for r in brand), "stridelab, stridelab shoes, stridelab discount code")
check("brand conversions", f"{b_conv:.0f}", "31")
check("brand conversion value", money(b_value), "3,970")
check("categories total conversions", f"{cat_conv:.0f}", "96")
check("brand share of campaign conversions", f"{b_conv / conv:.0%}", "26%")
check("brand share of categorised conversions", f"{b_conv / cat_conv:.0%}", "32%")
bs = camp["Brand - Search"]
check("Brand - Search: type / cost / conversions / lost IS budget",
      f"{bs['Campaign type']} / {num(bs['Cost']):,.0f} / {num(bs['Conversions']):.0f} / {bs['Search lost IS (budget)']}",
      "Search / 1,200 / 160 / 15.00%")
settings = (INPUT / "pmax-settings.md").read_text(encoding="utf-8")


def setting(name):
    for line in settings.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] == name:
            return cells[1]
    return None


check("brand exclusions in PMax", setting("Brand exclusions"), "None")

# --- Channels (check F, information only) --------------------------------------------------------
print("\nChannels (check F)")
ch = read("pmax-channels.csv")
for col in ("Cost", "Conversions", "Conv. value", "Impr."):
    check(f"channels add up to campaign {col}", round(sum(num(r[col]) for r in ch), 2), round(num(p[col]), 2))
expected_ch = {
    "Search": "60.0% / 80.0% / 4.93",
    "YouTube": "15.6% / 5.0% / 1.00",
    "Display": "14.4% / 8.3% / 1.69",
    "Discover": "6.7% / 4.2% / 2.17",
    "Gmail": "2.2% / 1.7% / 3.00",
    "Maps": "1.1% / 0.8% / 3.00",
}
for r in ch:
    c, n, v = num(r["Cost"]), num(r["Conversions"]), num(r["Conv. value"])
    check(f"{r['Channel']} cost share / conversion share / ROAS",
          f"{c / cost:.1%} / {n / conv:.1%} / {v / c:.2f}", expected_ch[r["Channel"]])
search_ch = next(r for r in ch if r["Channel"] == "Search")
check("Search channel conversions equal categories total", num(search_ch["Conversions"]), cat_conv)
check("Search channel value equals categories value", num(search_ch["Conv. value"]), cat_value)

# --- Final URL expansion (check G) ---------------------------------------------------------------
print("\nFinal URL expansion (check G)")
check("final URL expansion", setting("Final URL expansion"), "On")
check("URL exclusions", setting("URL exclusions"), "None")

# --- Overlap with Search (check H) ---------------------------------------------------------------
print("\nOverlap with Search (check H)")
search_types = {name for name, r in camp.items() if r["Campaign type"] == "Search"}
terms = {}
for r in read("search-terms.csv"):
    if r["Campaign"] in search_types:
        terms.setdefault(r["Search term"].lower(), r["Campaign"])
overlap = [(r["Search category"], terms[r["Search category"].lower()], num(r["Conversions"]))
           for r in cats if r["Search category"].lower() in terms]
check("categories equal to a Search campaign search term",
      "; ".join(f"{c} ({t})" for c, t, _ in overlap),
      "stridelab (Brand - Search); running shoes (Generic - Running Shoes); "
      "trail running shoes (Generic - Trail Shoes); hiking boots (Generic - Hiking Boots)")
check("PMax conversions in those categories", f"{sum(n for _, _, n in overlap):.0f}", "69")

bad = results.count(False)
print(f"\n{len(results) - bad} OK, {bad} MISMATCH")
sys.exit(1 if bad else 0)
