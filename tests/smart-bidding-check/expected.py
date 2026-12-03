#!/usr/bin/env python3
"""Recalculate the key numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 tests/smart-bidding-check/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from datetime import date, timedelta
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


# --- Business numbers from prompt.md ------------------------------------------------------
GROSS, SHIPPING, FEES, RETURNS = 0.45, 0.06, 0.02, 0.02
cm = GROSS - SHIPPING - FEES - RETURNS
be = 1 / cm
PERIOD_START, PERIOD_END, DELAY = date(2026, 10, 27), date(2026, 11, 25), 5
mature_end = PERIOD_END - timedelta(days=DELAY)

print("Business numbers")
check("contribution margin", f"{cm:.2f}", "0.35")
check("break-even ROAS", f"{be:.2f}", "2.86")
check("break-even as Target ROAS %", f"{be * 100:.0f}%", "286%")
check("break-even from gross margin only (trap)", f"{1 / GROSS:.2f}", "2.22")
check("period days", (PERIOD_END - PERIOD_START).days + 1, 30)
check("mature dates", f"{PERIOD_START.isoformat()} to {mature_end.isoformat()}", "2026-10-27 to 2026-11-20")

# --- Files --------------------------------------------------------------------------------
camps = {r["Campaign"]: r for r in read("campaigns.csv")}
strat = {r["Campaign"]: r for r in read("bidding-strategies.csv")}
by_action = read("campaigns-by-conversion-action.csv")
changes = read("bidding-change-history.csv")

print("\nConsistency between campaigns.csv and bidding-strategies.csv")
check("same campaigns", sorted(camps) == sorted(strat), True)
check("same conversions and value", all(
    num(camps[c]["Conversions"]) == num(strat[c]["Conversions (30 days)"])
    and num(camps[c]["Conv. value"]) == num(strat[c]["Conv. value"])
    and camps[c]["Bid strategy type"] == strat[c]["Bid strategy type"] for c in camps), True)
check("same targets", all(
    camps[c]["Target ROAS"] == strat[c]["Target"] for c in camps), True)

cost = {c: num(r["Cost"]) for c, r in camps.items()}
conv = {c: num(r["Conversions"]) for c, r in camps.items()}
value = {c: num(r["Conv. value"]) for c, r in camps.items()}

print("\nSpend by strategy")
total = sum(cost.values())
smart = sum(cost[c] for c in camps if camps[c]["Bid strategy type"] != "Manual CPC")
manual = total - smart
check("total cost", money(total), "20,050.00")
check("cost on smart strategies", money(smart), "16,750.00")
check("share on smart strategies", f"{smart / total:.1%}", "83.5%")
check("cost on manual CPC", money(manual), "3,300.00")
check("smart strategy campaigns", sum(1 for c in camps if camps[c]["Bid strategy type"] != "Manual CPC"), 7)

print("\nGoals each strategy bids on (Conversions column)")
bid_on = {}
for r in by_action:
    if num(r["Conversions"]) > 0:
        bid_on.setdefault(r["Campaign"], set()).add(r["Conversion action"])
mixed = [c for c, acts in bid_on.items() if len(acts) > 1]
check("campaigns bidding on more than one action", mixed, [])
check("newsletter campaign bids on", sorted(bid_on["Free Running Plan - Newsletter"]), ["Newsletter signup"])
nl_purchase_all = [num(r["All conv."]) for r in by_action
                   if r["Campaign"] == "Free Running Plan - Newsletter" and r["Conversion action"] == "Purchase"][0]
check("newsletter Purchase in All conv. only", nl_purchase_all, 6.0)
ga4_in_conv = sum(num(r["Conversions"]) for r in by_action if r["Conversion action"] == "Purchase - GA4")
check("Purchase - GA4 in Conversions (bid on)", ga4_in_conv, 0.0)
purchase_camps = [c for c, acts in bid_on.items() if "Purchase" in acts]
p_cost = sum(cost[c] for c in camps if c != "Free Running Plan - Newsletter")
p_conv = sum(num(r["Conversions"]) for r in by_action if r["Conversion action"] == "Purchase")
p_value = sum(num(r["Conv. value"]) for r in by_action if r["Conversion action"] == "Purchase")
check("purchase campaigns cost", money(p_cost), "19,250.00")
check("purchases", p_conv, 560.0)
check("purchase value", money(p_value), "59,700.00")
check("account purchase ROAS", f"{p_value / p_cost:.2f}", "3.10")
check("newsletter cost per sign-up", money(cost["Free Running Plan - Newsletter"] / conv["Free Running Plan - Newsletter"]), "2.00")

print("\nPer campaign: ROAS and contribution after ads (value x 0.35 - cost)")
expected_rows = {
    "Brand - Search": ("12.00", "3,840.00"),
    "Generic - Running Shoes": ("3.00", "300.00"),
    "PMax - All Products": ("3.60", "1,170.00"),
    "Generic - Trail Shoes": ("2.33", "-550.00"),
    "Generic - Hiking Boots": ("1.25", "-1,350.00"),
    "Display - Remarketing": ("1.10", "-615.00"),
}
for c, (roas, contrib) in expected_rows.items():
    check(f"{c} ROAS", f"{value[c] / cost[c]:.2f}", roas)
    check(f"{c} contribution", money(value[c] * cm - cost[c]), contrib)
check("Trail Shoes below break-even but above gross-margin break-even (trap)",
      (value["Generic - Trail Shoes"] / cost["Generic - Trail Shoes"] < be,
       value["Generic - Trail Shoes"] / cost["Generic - Trail Shoes"] > 1 / GROSS), (True, True))
check("Trail Shoes cost per purchase", money(cost["Generic - Trail Shoes"] / conv["Generic - Trail Shoes"]), "30.00")
check("account cost per purchase", money(p_cost / p_conv), "34.38")

print("\nCheck A: conversions for the strategy (rule of thumb 15 / 30)")
under15 = [c for c in camps if camps[c]["Bid strategy type"] != "Manual CPC"
           and conv[c] < 15 and camps[c]["Status"] == "Enabled"]
check("smart campaigns under 15 conversions", under15, ["Display - Remarketing", "Search - Winter Jackets (new)"])
check("Display conversions", conv["Display - Remarketing"], 10.0)
check("Hiking Boots conversions (manual CPC, 15-29)", conv["Generic - Hiking Boots"], 20.0)

print("\nCheck C: targets against break-even")
rs_target = num(camps["Generic - Running Shoes"]["Target ROAS"]) / 100
check("Running Shoes target / break-even", f"{rs_target / be:.2f}", "1.05")
old = [r for r in changes if r["Campaign"] == "Generic - Running Shoes"][0]
old_target = num(old["Old value"]) / 100
change_day = date.fromisoformat(old["Date"])
check("Running Shoes earlier target below break-even", (old["Old value"], old_target < be), ("250%", True))
check("days on 250% target", (change_day - PERIOD_START).days, 7)
pm = [r for r in changes if r["Campaign"] == "PMax - All Products"][0]
pm_old, pm_new = num(pm["Old value"]), num(pm["New value"])
check("PMax target change", f"{pm['Old value']} -> {pm['New value']} on {pm['Date']}", "300% -> 350% on 2026-11-19")
check("PMax target change size", f"{(pm_new - pm_old) / pm_old:.1%}", "16.7%")
check("PMax mature days after the change", (mature_end - date.fromisoformat(pm["Date"])).days + 1, 2)
check("PMax actual against new target", value["PMax - All Products"] / cost["PMax - All Products"] >= pm_new / 100, True)

print("\nCheck E and F: status, budget")
check("Learning", sorted(c for c in strat if strat[c]["Status"] == "Learning"),
      ["PMax - All Products", "Search - Winter Jackets (new)"])
lim = sorted(c for c in strat if strat[c]["Status"] == "Limited by budget")
check("Limited by budget", lim, ["Brand - Search", "Generic - Trail Shoes"])
lost = {c: camps[c]["Search lost IS (budget)"] for c in lim}
check("lost IS (budget)", lost, {"Brand - Search": "15.00%", "Generic - Trail Shoes": "30.00%"})
target_budget_limited = [c for c in camps if camps[c]["Bid strategy type"] in ("Target ROAS", "Target CPA")
                         and camps[c]["Search lost IS (budget)"] not in ("--", "< 10%")
                         and num(camps[c]["Search lost IS (budget)"]) >= 10]
check("budget-limited Target ROAS / CPA campaigns", target_budget_limited, [])
br = [r for r in changes if r["Campaign"] == "Brand - Search"][0]
check("Brand budget cut", f"{br['Old value']} -> {br['New value']} on {br['Date']}", "50.00 -> 42.00 on 2026-11-12")
check("Brand +10% budget test", money(num(camps["Brand - Search"]["Budget"]) * 1.10), "46.20")
wj = [r for r in changes if r["Campaign"] == "Search - Winter Jackets (new)"][0]
check("Winter Jackets launched inside the delay", date.fromisoformat(wj["Date"]) > mature_end, True)
check("Winter Jackets immature spend", money(cost["Search - Winter Jackets (new)"]), "250.00")
check("Black Friday paused, recorded spend", (camps["Black Friday 2025 - Old Promo"]["Status"],
                                              money(cost["Black Friday 2025 - Old Promo"])), ("Paused", "900.00"))

print()
if all(results):
    print(f"All {len(results)} numbers match expected.md.")
    sys.exit(0)
print(f"{results.count(False)} of {len(results)} numbers do not match.")
sys.exit(1)
