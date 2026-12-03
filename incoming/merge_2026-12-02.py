"""Merge the Haiku arm's sourced entries into entries.toml (run once, 2026-12-02).
Drops the five 'heard' leads that she either confirmed or replaced, then appends her entries."""
import io
import re

main = io.open("entries.toml", encoding="utf-8", newline="").read()
new = io.open("incoming/claude_haiku_2026-12-02.toml", encoding="utf-8", newline="").read()

DROP = [
    "National Popular Vote compact reported at 222 electoral votes",
    "Geoffrey Hinton reported saying AI may already be conscious",
    "Mustafa Suleyman op-ed reported on Anthropic and model rights",
    "Glacier collapse and flood on the Nepal",
    "Other 2026 events from year-in-review lists",
]
blocks = re.split(r"(?m)^(?=\[\[entry\]\])", main)
kept = [b for b in blocks if not any(d in b for d in DROP)]
assert len(blocks) - len(kept) == len(DROP), (len(blocks), len(kept))

# A model is "they", not "it" (house rule; her entry about the OpenAI research model).
fixes = [
    ("and left that spending out of its final report", "and left that spending out of their final report"),
    ("so it went through other wallet addresses it could reach", "so they went through other wallet addresses they could reach"),
]
for old, repl in fixes:
    assert new.count(old) == 1, old
    new = new.replace(old, repl)

start = new.index("[[entry]]")
out = "".join(kept).rstrip() + "\n\n# ───────── sourced by Claude (Haiku 5.5) by web search, 2026-12-02; merged by Ace ─────────\n\n" + new[start:].rstrip() + "\n"
io.open("entries.toml", "w", encoding="utf-8", newline="").write(out)
print("entries now:", out.count("[[entry]]"))
