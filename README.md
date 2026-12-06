# SellWeek — three posts to sell one product this week

Turn one product photo and price into ready-to-post sales content:
3 posts, captions, DM replies, and a posting schedule — in the seller's own
language.

**Free skill. No subscriptions. No AI avatars. Real product, real shop.**

## What it does

Give SellWeek a product photo, a price, and a few real facts. It gives you
back, per product:

- **3 posts** — hook, proof, offer — each with a caption and hashtags
- **5 DM replies** — paste-ready answers to the messages buyers actually send
- **1 phone-shot video script** — a 15–30s reel/TikTok shot list you film
  yourself, on your phone
- **Posting times** — which day, what time, in your timezone

Every claim traces to a fact you gave. Every price is recomputed before it
is written. Nothing is invented — no fake discount, no fake deadline, no
fake stock.

## Who it is for

Small sellers on Instagram, WhatsApp, and TikTok: handmade goods, local
shops, one-person stores. If you make it or sell it yourself, this is for you.

## How to use it

1. Open `SKILL.md` in your AI agent (Claude Code, Cursor, Codex — any agent
   that reads skills).
2. Give it the 7 inputs it asks for: photo, name, price, offer, 3–5 facts,
   stock, platform/language/timezone.
3. Get your pack. Post it. Answer DMs within the hour.

Templates live in `templates/`; a complete worked example (a real Etsy
leather wallet, $149) is in `examples/baltleather-wallet.md`.

## The wedge — why not just use Predis or AdCreative?

| | SellWeek | Predis / AdCreative / Creatify |
|---|---|---|
| Price | Free skill | $15–$39/month |
| Posts + DM replies + schedule in one pack | Yes | Separate tools or paid plans |
| DM replies that close the sale | Yes | No |
| Persian / Arabic / Turkish sellers served | Yes (coming) | No |
| Real product, phone-shot scripts | Yes | AI renders / avatars |

## Free vs paid

**Free (this skill):** 3 posts + captions + hashtags, 5 DM replies, 1 video
script + shot list, posting times — per product.

**Paid service:** full 7-day pack per product, 30-day content calendar,
full DM pack, scheduling. Fixed packs, paid in USDT (TRC-20).
Contact: kamalmosadegh6977@gmail.com

## Quality gate

The worked example passes `tests/check_skill.py` (38 checks: offer math,
fact grounding, no generic filler, hashtag counts, video length, and the
free/paid boundary). Run it yourself:

```bash
python3 tests/check_skill.py
```

## Roadmap

- **v1 (English)** — this repo.
- **Benchmark** — ≥5 real products × 3 rounds vs a naive prompt and Predis.
  No launch without a pass.
- **Persian version** — January 2027, for the pre-Nowruz Esfand season.
  Arabic and Turkish after that.

## License

MIT. Use it, share it, sell with it.
