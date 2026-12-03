# Getting the data

Two routes. Use the Meta Ads connector when it's connected; otherwise ask for two Ads Manager exports. Either way, end with `ads_tagged.csv` and `daily_frequency.csv` in the formats at the bottom.

## Route A: Meta Ads connector

Tool names vary a little between connector versions; go by each tool's own description. With the official Meta Ads connector:

1. **Find the account.** `ads_get_ad_accounts`. If there are several, ask which one. Check it's queryable.
2. **Verify field names.** The connector requires checking fields first with `ads_get_field_context`. Typical canonical names: `id, name, campaign_name, adset_name, amount_spent, impressions, link_click, landing_page_view, results, creative_id, effective_status, created_time`, plus the primary result event and its value (e.g. `omni_purchase`, `omni_purchase_values`, `lead`, or a custom conversion).
3. **Pull every ad that spent.** `ads_get_ad_entities` with `level: "ad"`, `time_range: {"since": ..., "until": ...}`, the fields above, and a filter of `amount_spent GREATER_THAN 0`. Page through `next_cursor` until there are no more pages. Don't pass `time_increment` here: you want one row per ad for the whole window.
4. **Pull the creatives.** `ads_get_creatives` with the `creative_ids` from step 3 (100 at a time) and fields `body, title, object_type, video_id, child_attachments, product_set_id, object_story_id, source_instagram_media_id, thumbnail_url, link_url, object_story_spec, asset_feed_spec`. This is what you tag from.
5. **Pull daily frequency.** `ads_get_ad_entities` with `time_increment: "1"`, `date_preset: "last_7d"`, fields `id, name, frequency, amount_spent, reach, impressions`: once at `level: "ad_account"` and once at `level: "adset"` (adset level with an `amount_spent GREATER_THAN 0` filter). Keep each day's frequency exactly as returned. Never compute frequency yourself.

Process everything in code (pandas or plain Python). When a field comes back as text, convert it to a number before adding anything up.

If the connector errors on sign-in, tell the owner in one line to reconnect Meta in their connector settings, then offer Route B. Don't keep retrying.

## Route B: Ads Manager exports

Ask the owner for two CSV exports:

**Export 1: ads for the whole window**
1. Ads Manager → **Ads** tab → set the date range (e.g. last 180 days).
2. Columns → Customize: Ad name, Ad ID, Campaign name, Ad set name, Delivery, Amount spent, Impressions, Link clicks, Landing page views, **the primary result** (e.g. Purchases, Leads, or the custom conversion), and its conversion value if they sell online.
3. Filter to ads with spend > 0. **Reports → Export table data → CSV.**

**Export 2: daily frequency, last 7 days**
1. **Campaigns** tab → date range: last 7 days → Breakdown → By time → **Day**.
2. Columns: Ad set name, Reach, Impressions, Frequency, Amount spent. Export once from the **Ad sets** tab, and add the account total row (or the account-level view) too.

With exports you won't have the creative text and format for every ad. Get them from ad names, from preview screenshots the owner uploads (you can look at images), or by asking the owner to describe the top 15 spenders. Tag what you can and note the rest in `assumptions`.

## ads_tagged.csv (one row per ad)

| column | required | notes |
|---|---|---|
| `ad_id` | yes | |
| `ad_name` | yes | |
| `campaign`, `adset` | recommended | |
| `spend` | yes | number |
| `impressions` | yes | number |
| `link_clicks` | recommended | for CTR |
| `landing_page_views` | recommended | for landing page conversion |
| `results` | yes | the **primary** result only |
| `result_value` | optional | revenue or value, for ROAS / AOV / average gift |
| `lane` | optional | `primary` (default) or `other` |
| `concept`, `format`, `copy_angle`, `sub_category` | yes | see concept-taxonomy.md |
| `blend`, `concept_detail` | optional | |
| `market`, `tier` | optional | multi-location only |
| `status`, `created`, `link`, `tag_note` | optional | `link` = a preview or post URL the owner can click |

## daily_frequency.csv (one row per entity per day)

| column | notes |
|---|---|
| `date` | YYYY-MM-DD |
| `level` | `Account` or `Ad set` |
| `id` | the account or ad set ID |
| `name` | ad set name (or the account name) |
| `frequency` | exactly as Meta reported for that one day |
| `spend` | that day's spend |

If you can't get daily frequency, run the script without `--daily`; the frequency section is then hidden and the narrative should say frequency wasn't read.
