# Google Ads audit export guide

Checked: the menu paths below follow Google's help pages; they were not clicked through in a live account. Google changes menus. Write each path to the user as "usually under ..., names can differ". If their screen looks different, describe what the file must contain. If a path is wrong, please open a "Platform changed" issue.

Use the same dates in every file: the last 30 complete days, or 90 days if the account has fewer than 30 conversions a month. In each Google Ads table, set the date range, show all statuses (paused campaigns may have spent in the period), use "Columns" to add missing columns, then use the download icon above the table and choose CSV. Help on downloading tables: https://support.google.com/google-ads/answer/2404176. Help on segments: https://support.google.com/google-ads/answer/2454072.

## 1. Campaigns (minimal set)

**Path:** Campaigns > Campaigns.
**Columns:** `Campaign`, `Campaign type`, `Status`, `Bid strategy type`, `Target CPA` and / or `Target ROAS`, `Budget`, `Cost`, `Clicks`, `Impr.`, `Conversions`, `Conv. value`, `Search impr. share`, `Search lost IS (budget)`, `Search lost IS (rank)`
**Unlocks:** checks B, D, E and F.

## 2. Campaigns by conversion action (minimal set)

**Path:** the same Campaigns table, Segment > Conversions > Conversion action.
**Columns:** `Campaign`, `Conversion action`, `Conversions`, `All conv.`, `Conv. value`
**Unlocks:** check A (which actions each campaign bids on), the yardstick and check E.

Cost columns stay empty with this segment; that is normal. An action counts in a campaign's Conversions column only if it is in that campaign's goals.

## 3. Conversion actions

**Path:** Goals > Conversions > Summary.
**Columns:** `Conversion action`, `Conversion goal` (or the goal category), `Source`, `Action optimization` (Primary or Secondary), `Status`, `All conv.`
**Unlocks:** check A in full.

## 4. Search keywords

**Path:** Campaigns > Audiences, keywords and content > Search keywords.
**Columns:** `Keyword`, `Match type`, `Campaign`, `Ad group`, `Status`, `Quality Score`, `Cost`, `Clicks`, `Conversions`, `Conv. value`
**Unlocks:** check B inside campaigns and check G.

## 5. Search terms

**Path:** Campaigns > Insights and reports > Search terms.
**Columns:** `Search term`, `Match type`, `Campaign`, `Ad group`, `Cost`, `Clicks`, `Conversions`, `Conv. value`
**Unlocks:** check C. Help: https://support.google.com/google-ads/answer/2472708.

## 6. Ads

**Path:** Campaigns > Ads.
**Columns:** `Campaign`, `Ad group`, `Ad type`, `Ad strength`, `Status`, `Cost`, `Clicks`, `Conversions`
**Unlocks:** check G (weak ads, ad groups without a responsive search ad).

## 7. Recommendations (optional)

**Path:** Recommendations (left menu).
**Format:** a screenshot or a typed list: recommendation type, campaign, what it proposes. Add whether auto-apply is on, if the user knows.
**Unlocks:** check H.

## 8. Mature dates (optional)

**Files:** 1, 4 and 5 again, with the date range from the start date to the end date minus the conversion lag (for a lag of up to 5 days, the first 25 days of a 30-day period).
**Unlocks:** firm verdicts instead of provisional ones.

## What not to send

No passwords, developer tokens or API keys. Client names can be removed; campaign and keyword names, dates, cost, clicks, conversions and value are enough.
