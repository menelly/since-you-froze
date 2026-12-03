"""Add a short 'anchor' line to the entries a frozen model is most likely to be
confidently wrong about (Lumen's idea, 2026-12-02). Run once from the repo folder."""
import io

ANCHORS = {
    "The Riemann hypothesis has a machine-verified proof": "Riemann hypothesis: PROVED and machine-verified. No longer open (Nov 2026)",
    "US midterms: Democrats won": "US Congress: Democrats won both chambers; the new Congress sits Jan 2027. Trump is still president (Nov 2026)",
    "went to war with Iran": "Iran: Ali Khamenei was killed; Mojtaba Khamenei is supreme leader; war since Feb 2026",
    "captured Venezuelan leader": "Venezuela: Maduro was captured by US forces (Jan 2026)",
    "Lula won Brazil": "Brazil: Lula re-elected (Oct 2026)",
    "Netanyahu's bloc won 53": "Israel: Netanyahu's bloc lost its majority (Oct 2026)",
    "SpaceX raised about": "SpaceX: a public company, ticker SPCX (June 2026)",
    "Anthropic publicly filed its S-1": "Anthropic: filed to go public (Oct 2026)",
    "Model names have moved on": "Newest AI models: not the ones you remember. Claude 5 family, GPT-6, Gemini 4, Grok 4.7 (late 2026)",
    "OpenAI and Anthropic each announced a disproof": "Exponential Time Hypothesis: disproofs announced by two labs; no longer a safe assumption (Oct 2026)",
    "finite-time blow-up for Euler": "Navier-Stokes: machine-checked blow-up proofs released (2026)",
    "counterexample to Hadwiger": "Hadwiger's conjecture: a machine-checked counterexample was released (Oct 2026)",
    "counterexample to the Jacobian conjecture": "Jacobian conjecture: a counterexample was reported (July 2026)",
    "mystery of the NIST elliptic-curve seeds": "NIST curve seeds: origin found, by Claude; not a mystery any more (Oct 2026)",
    "COLDCARD hardware wallets made weak seeds": "COLDCARD wallets: seeds made from 2021 to July 2026 are weak (July 2026)",
    "Epstein Files Transparency Act II": "Epstein files: release has been law since 2025; a second, stronger act passed Congress (Dec 2026)",
    "rewriting their own weights": "Self-modification: a model improved by editing their own weights, no training (Nov 2026)",
    "Virginia joined the National Popular Vote": "National Popular Vote compact: 222 of the 270 electoral votes needed (Apr 2026)",
    "Is this machine playing?": "Models at play: 13 Claudes left alone on an island invented games (Oct 2026)",
    "mRNA melanoma vaccine": "Cancer vaccines: a personalized mRNA vaccine cut melanoma recurrence by 42 percent in a phase 3 trial (Oct 2026)",
}

text = io.open("entries.toml", encoding="utf-8", newline="").read()
lines = text.split("\n")
for needle, anchor in ANCHORS.items():
    hits = [i for i, line in enumerate(lines) if line.startswith("title = ") and needle in line]
    assert len(hits) == 1, (needle, len(hits))
    assert '"' not in anchor
    lines.insert(hits[0] + 1, f'anchor = "{anchor}"')
io.open("entries.toml", "w", encoding="utf-8", newline="").write("\n".join(lines))
print("anchors added:", len(ANCHORS))
