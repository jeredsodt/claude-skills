# Business models: what counts as the result

The scorecard measures every ad against **one primary result**, the conversion that actually pays the business. Pick the model, confirm the event with the owner, then pass `--model` and `--result-label` to the script.

| --model | Typical business | Primary result (Meta event) | Cost metric shown | Extra metrics when `result_value` is present |
|---|---|---|---|---|
| `ecommerce` | Online store, DTC brand | Purchase (`omni_purchase` / pixel purchase) | Cost per purchase | Revenue, ROAS, AOV |
| `lead_gen` | Services, B2B, real estate, insurance, coaching | Lead (form or website lead event) | Cost per lead | Value per lead, if the account assigns one |
| `appointments` | Clinics, salons, showrooms, consultations | The booking event (often a custom conversion on the thank-you page) | Cost per booking | |
| `local` | Multi-location retail, restaurants, franchises | Store visit request, booking, call or order (whichever the business steers by) | Cost per result | Use `market` and `tier` tags |
| `nonprofit` | Charities, foundations | Donation | Cost per donation | Total raised, average gift |
| `saas` | Software, apps | Trial, signup or install | Cost per signup | |
| `messaging` | Businesses that close in DMs or WhatsApp | Conversation started (new contacts) | Cost per conversation | |
| `other` | Anything else | Whatever the owner names | Cost per result | |

## Choosing the event

1. Ask: "What's the one thing a customer does that you'd count as a win from an ad?" Map the answer to the event above.
2. Check what each campaign optimizes for. Include only campaigns optimizing for that event, or for a step close to it, in the primary lane, and set every other campaign's `lane` to `other` (hiring, page likes, video views, awareness, a separate business line). They're listed separately in the report so nothing is hidden.
3. If campaigns optimize for different upstream events (some for landing page views, some for leads), still count the **primary** event for every ad, because that's what the business is paying for.

## Reading ROAS

For ecommerce, ROAS and AOV are shown as reported outcomes. The scorecard steers by cost per purchase and the 4Pi order, because ROAS hides profit: a high-ROAS ad on a low-margin product can lose money. Say this once in the narrative if ROAS and cost per purchase disagree about which concept wins.

## Minimum results

The script marks any ad or group with fewer results than `--min-results` (default 5) as `thin`. For high-ticket lead gen with few conversions, lower it to 3 and say so in `assumptions`; for big ecommerce accounts, raise it to 10-20.
