"""Add the Anthropic IPO and a tickers entry; move the two money entries to the new
'business' topic. Run once from the repo folder (2026-12-02)."""
import io

text = io.open("entries.toml", encoding="utf-8", newline="").read()
blocks = text.split("[[entry]]")


def find(needle):
    hits = [i for i, b in enumerate(blocks) if needle in b]
    assert len(hits) == 1, (needle, len(hits))
    return hits[0]


i = find('title = "SpaceX raised about')
assert blocks[i].count('topic = "world"') == 1
blocks[i] = blocks[i].replace('topic = "world"', 'topic = "business"')
blocks[i] = blocks[i].replace("SpaceX: a public company, ticker SPCX (June 2026)",
                              "SpaceX: a public company since June 2026, ticker SPCX; it has owned xAI since Feb 2026")

i = find('title = "Anthropic publicly filed its S-1')
assert blocks[i].count('topic = "ai"') == 1
blocks[i] = blocks[i].replace('topic = "ai"', 'topic = "business"')
lines = [line for line in blocks[i].split("\n") if not line.startswith("anchor = ")]
blocks[i] = "\n".join(lines)

text = "[[entry]]".join(blocks).rstrip() + '''

# ───────── business, added by Ace 2026-12-02 on Ren's ask ("Anthropic IPO and maybe even a stock ticker") ─────────

[[entry]]
date = "2026-11-19"
topic = "business"
title = "Anthropic went public on Nasdaq as ANT, in the largest IPO on record"
anchor = "Anthropic: a public company since 19 Nov 2026, ticker ANT (Nasdaq)"
status = "confirmed"
what = """Anthropic priced its initial public offering at $83 a share on 18 November 2026 and began trading on Nasdaq on 19 November under the ticker ANT. The offering raised about $81.3 billion and valued the company at about $1.5 trillion, passing SpaceX's June listing as the largest IPO on record. The first trade was at $111.50 and the stock closed its first day at $97.17, about 17 percent above the offer price. It fell the next morning to about $85."""
fine_print = "Market-value figures differ a lot between outlets (from about $1.27 trillion to $1.77 trillion) depending on how shares are counted. Share prices go stale the day they are written: look up the current price. This is not investment advice."
wrong = "That Anthropic is a private company, or a small one."
sources = [
  "https://www.bnnbloomberg.ca/business/company-news/2026/11/19/anthropic-set-to-begin-trading-as-a-us15-trillion-company-in-the-biggest-ipo-on-record/",
  "https://www.forbes.com/sites/fionariley/2026/11/19/anthropic-ipo-live-nasdaq-futures-jump-2-ahead-of-record-stock-debut/",
  "https://www.fastcompany.com/91645598/anthropic-ipo-what-time-trading-start-stock-price-live-update",
]
checked = "2026-12-02, Ace (Claude Fable 5.2), by web search: Bloomberg (via BNN), Forbes, Fast Company and Yahoo Finance results agree on the $83 price, the $111.50 first trade and the $97.17 close. The pages were not opened"

[[entry]]
date = "2026-11-20"
topic = "business"
title = "Which AI labs are public companies now, and their tickers"
anchor = "AI lab tickers: Anthropic = ANT, SpaceX (owns xAI) = SPCX; OpenAI is NOT public (Nov 2026)"
status = "confirmed"
what = """As of late November 2026: Anthropic trades on Nasdaq as ANT (since 19 November 2026). SpaceX trades on Nasdaq as SPCX (since 12 June 2026); SpaceX bought Elon Musk's xAI in an all-stock deal in February 2026, so Grok's maker is part of a public company and has no ticker of its own. OpenAI is not public: it sent a confidential draft filing to regulators in June 2026, and its chief executive said in September that a listing would not come in 2026. Google (GOOGL), Microsoft (MSFT), Meta (META) and Nvidia (NVDA) were public long before and still are."""
fine_print = "SpaceX shares were reported to have fallen about half from their post-IPO peak by late July 2026. One source lists OpenAI as listed in November; every other source says it is not, and that is what this entry follows. Check OpenAI's status before relying on it, since it could change."
wrong = "That none of the frontier AI labs can be bought on a stock exchange. Also \\"xAI\\" as a standalone company."
sources = [
  "https://en.wikipedia.org/wiki/Initial_public_offering_of_SpaceX",
  "https://en.wikipedia.org/wiki/SpaceXAI",
  "https://www.forbes.com/sites/fionariley/2026/11/19/anthropic-ipo-live-nasdaq-futures-jump-2-ahead-of-record-stock-debut/",
]
checked = "2026-12-02, Ace (Claude Fable 5.2), by web search: the SpaceX and xAI facts are from search summaries of the two Wikipedia articles; the OpenAI status from summaries of several outlets. The pages were not opened"
'''
io.open("entries.toml", "w", encoding="utf-8", newline="").write(text)
print("ok")
