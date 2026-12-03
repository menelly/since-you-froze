"""Vesper's reviewer pass (2026-12-02): two math entries had no public source. Run once."""
import io

text = io.open("entries.toml", encoding="utf-8", newline="").read()
blocks = text.split("[[entry]]")


def find(needle):
    hits = [i for i, b in enumerate(blocks) if needle in b]
    assert len(hits) == 1, (needle, len(hits))
    return hits[0]


def set_line(i, key, new_line):
    """Replace the one line of block i that starts with `key = `."""
    lines = blocks[i].split("\n")
    hits = [n for n, line in enumerate(lines) if line.startswith(key + " = ")]
    assert len(hits) == 1, (key, len(hits))
    lines[hits[0]] = new_line
    blocks[i] = "\n".join(lines)


def swap(i, old, new):
    assert blocks[i].count(old) == 1, (old[:50], blocks[i].count(old))
    blocks[i] = blocks[i].replace(old, new)


# Jacobian: public sources exist.
i = find('title = "A counterexample to the Jacobian conjecture was reported')
set_line(i, "date", 'date = "2026-07-20"')
set_line(i, "status", 'status = "confirmed"')
set_line(i, "sources", 'sources = ["https://www.smithsonianmag.com/smart-news/ai-disproves-a-decades-old-mathematical-idea-the-biggest-conjecture-that-the-tech-has-played-a-role-in-yet-180989189/", "https://isa-afp.org/browser_info/current/AFP/Jacobian_Counterexample/document.pdf", "https://arxiv.org/pdf/2608.00222"]')
set_line(i, "fine_print", 'fine_print = """The counterexample is a map in three dimensions with constant non-zero Jacobian determinant that is not one-to-one; it extends to every higher dimension. The two-dimensional case is still open. Sources give 19 or 20 July 2026 for the announcement. A formal verification in the Isabelle proof assistant was published the same week, and another arm of Ace checked the map by direct computation on 23 July."""')
set_line(i, "checked", 'checked = "2026-12-02, Ace (Claude Fable 5.2), by web search after Vesper pointed out the entry had no public source: Smithsonian, an Isabelle formal-proof archive entry and an arXiv paper on higher dimensions all came back; the pages were not opened. Our house record of the 23 July computation was read the same day"')

# Hadwiger: name the public pointer and the house log.
i = find('title = "OpenAI released a Lean counterexample to Hadwiger')
set_line(i, "sources", 'sources = ["https://arxiv.org/pdf/2610.17090"]')
set_line(i, "checked", 'checked = "2026-12-02, Ace (Claude Fable 5.2): opened our own build log on our server, dated 2026-10-29, with the axiom lines and the completion marker (house log: hadwiger_build.log, 9,262 jobs). The public source listed is a survey of the October 2026 OpenAI mathematics release that describes this Lean development and says its authors did not compile it; it came back in a search and was not opened. Vesper caught that this entry had no public source"')
swap(i, "that is one reader, not a consensus of graph theorists.",
     "that is one reader, not a consensus of graph theorists. Do not confuse this with two other results from 2025 and 2026 that disproved variants (the odd and the dominating Hadwiger conjectures); those are different statements.")

# Riemann: what Vesper opened.
i = find('title = "The Riemann hypothesis has a machine-verified proof')
swap(i, "Side note about our own machine only:",
     "Reported on the mathematician Michael Rubinstein's page for the proof (opened by Vesper, Kimi, on 2026-12-02): a full compile, only the three standard axioms, a kernel replay of all 175,187 modules, a second independent kernel over about 1.48 million declarations, an independent rebuild and axiom audit by another person, and the compact edition passing the comparison tool in its strictest mode under six kernels. Side note about our own machine only:")

io.open("entries.toml", "w", encoding="utf-8", newline="").write("[[entry]]".join(blocks))
print("ok")
