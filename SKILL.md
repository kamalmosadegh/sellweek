---
name: sellweek
description: Turn one product photo and price into ready-to-post sales content — 3 posts with captions and hashtags, 5 DM replies, a phone-shot video script, and posting times — in the seller's own language. Use when a small seller wants to sell one product on Instagram, WhatsApp, or TikTok this week.
---

# SellWeek — three posts to sell one product this week

SellWeek turns a small seller's product photo and price into ready-to-post
sales content: 3 posts, DM replies, and a posting schedule. No AI avatars, no rendered video, no generic filler: every
line is built from the seller's real product facts, and every price in the
output is checked against the seller's real numbers.

## When to use it

- A small seller has ONE product to push this week and a photo of it.
- The seller posts on Instagram, WhatsApp, or TikTok and answers buyers in DMs.
- The seller wants posts + captions + DM replies + a posting plan, not just
  one caption.
- Use it in the seller's own language. English is fully supported in v1;
  Persian, Arabic, and Turkish templates ship in later versions.

## When NOT to use it

- The seller has no photo of the real product. Never write content for a
  product you cannot see — ask for the photo first.
- The seller wants a full 7-day pack, a 30-day calendar, or a full DM pack.
  That is the paid SellWeek service, not this free skill (see
  "Free vs paid" below).
- The seller wants AI-generated product images or AI avatar videos. SellWeek
  writes scripts for phone-shot footage of the real product only.

## Inputs — ask for these, use nothing else

Ask the seller for all seven. If one is missing, ask — never invent it.

1. **Product photo** (the real product, not a stock photo).
2. **Product name** — exactly as the seller sells it.
3. **Price** — the real selling price, with currency.
4. **Offer** — the seller's real offer, if any (e.g. "10% off this week",
   "buy 2, get free shipping"). If there is no offer, say so and write
   without one. Never invent a discount, a deadline, or free shipping.
5. **3–5 real facts** — material, how it is made, who makes it, size,
   what it fits, care. Facts come from the seller or the listing, nowhere else.
6. **Stock / scarcity** — only if true and checkable (e.g. "only 5 left").
   Never invent urgency.
7. **Platform + language + timezone** — where it will be posted, in what
   language, and the seller's local time (posting times depend on it).

## The free pack — what you deliver per product

Exactly this, no more, no less:

| # | Deliverable | Spec |
|---|---|---|
| 1 | **3 posts** | One per archetype below, each with its own caption + hashtags. |
| 2 | **3 captions** | One per post. Hook first, facts second, offer third, CTA last. |
| 3 | **Hashtags** | 5–10 per post, specific to the product and buyer, never generic spam. |
| 4 | **5 DM replies** | For the 5 buyer messages sellers actually get (see `templates/dm-replies.md`). |
| 5 | **Phone-shot video script** | One 15–30s reel/TikTok script + shot list for footage the seller films on their phone (see `templates/video-script.md`). |
| 6 | **Posting times** | Day + time for each of the 3 posts, in the seller's timezone (see `templates/posting-schedule.md`). |

Worked example of a complete free pack:
`examples/baltleather-wallet.md`.

## The 3 post archetypes (one post each, in this order)

### Post 1 — The hook: problem → product
Open with the buyer's problem in their own words, then show the product as
the answer. One specific fact, one photo detail the buyer can see.
Template: `templates/post-templates.md` (A).

### Post 2 — The proof: real product, real hands
Show the product being used, held, or made. Material, maker, craft — the
things a mass-produced rival cannot claim. No superlatives without a fact
behind them ("handmade" is a fact only if the seller makes it by hand).
Template: `templates/post-templates.md` (B).

### Post 3 — The offer: price, math, deadline
State the price, the offer, and the saving in plain numbers — and check the
math before you write it. Example: $149 at 10% off = $134.10, save $14.90.
If the offer has a deadline, it must be the seller's real deadline. End with
one clear action: "DM 'WALLET' to order" (one word the buyer types, so the
seller can find the order in the inbox).
Template: `templates/post-templates.md` (C).

## Caption rules

- **Hook in the first line.** The first line is all most buyers read. It
  must name the buyer or their problem, not the product ("Your wallet
  shouldn't bulge in your pocket" beats "Our new wallet is here").
- **One fact per sentence.** Every claim must trace to an input fact. If you
  cannot point at the input it came from, delete the sentence.
- **Price appears once per caption, with the currency.** Offer math appears
  once, in Post 3, and must be arithmetically correct.
- **One CTA per caption, at the end.** Never two ("DM us and click the link").
- **No generic filler.** Banned phrases: "amazing product", "best quality",
  "premium", "don't miss out", "limited time only" (unless the seller gave a
  real deadline), "order now!!!" — see the full list in
  `templates/caption-templates.md`.
- **Hashtags:** 5–10, mixed product + buyer-intent + niche
  (e.g. `#handmadewallet #slimwallet #leathercraft`), never `#love #instagood`
  style spam, never more than 10.

## DM reply rules

Write replies the seller can paste as-is. Each reply: answers the question,
states the fact, and moves toward the order in one line. Never promise what
the seller did not confirm (shipping time, returns, stock). Templates for
the 5 standard buyer messages — price, shipping, "is it available?",
"is it real leather?", "can I get a discount?" — are in
`templates/dm-replies.md`. If the buyer asks something outside the 5, draft
one reply from the input facts and flag it as "check before sending".

## Video script rules

- 15–30 seconds, 5–7 shots, all filmable on a phone in the seller's shop or
  home. No studio, no drone, no actor.
- Shot 1 is the hook (0–3s): the product in a hand, or the problem.
- Every shot names what is on screen, what is said or shown as text, and how
  long it lasts. Template: `templates/video-script.md`.
- Never write a line the seller cannot film ("aerial shot of the workshop").

## Posting times

Default windows (seller's local time): weekday lunch 11:00–13:00, evening
19:00–21:00; weekend late morning 10:00–12:00. Spread the 3 posts over 3
different days — never all 3 on one day. Template:
`templates/posting-schedule.md`.

## Quality checks — run before handing the pack over

1. **Fact check:** every claim traces to an input fact. No invented material,
   origin, discount, deadline, or stock number.
2. **Math check:** recompute every price, discount, and saving. One wrong
   number destroys trust — and the sale.
3. **Filler check:** no banned phrase from `templates/caption-templates.md`.
4. **Specificity check:** each post names at least 2 product-specific facts
   (material, maker, price, size, stock). If two posts could describe any
   product, rewrite them.
5. **DM check:** all 5 replies present, each ends with a next step toward
   the order.
6. **Boundary check:** the pack contains exactly the free tier — no 7-day
   pack, no 30-day calendar, no full DM pack, no scheduling service.

The automated form of checks 1–6 for the worked example lives in
`tests/check_skill.py`. Run it with `python3 tests/check_skill.py`.

## Free vs paid — the boundary

**Free (this skill):** 3 posts + captions + hashtags, 5 DM replies, 1 video
script + shot list, posting times — per product.

**Paid service (not in this skill):** full 7-day pack per product, 30-day
content calendar, full DM pack, scheduling. Fixed packs, paid in USDT
(TRC-20). Contact: kamalmosadegh6977@gmail.com.

Do not include paid-tier content in a free pack, and do not promise it.
If the seller asks for it, point them at the paid service.

## Language notes

- Write in the seller's language, in the seller's sales tone — plain words a
  buyer actually uses, not marketing English.
- v1 is English. Persian, Arabic, and Turkish ship later; do not
  machine-translate this skill and call it a version — each language gets
  its own templates, written by a speaker of that language.
