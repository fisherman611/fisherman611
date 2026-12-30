"""Generate the profile SVGs (light and dark). Run: python assets/build.py"""
from html import escape
from math import hypot
from pathlib import Path

OUT = Path(__file__).parent / "cards"
OUT.mkdir(exist_ok=True)
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
THEMES = {
    "light": dict(bg="#ffffff", bar="#f6f8fa", line="#d0d7de", text="#1f2328", dim="#59636e",
                  blue="#0969da", solid="#0b3d75"),
    "dark": dict(bg="#0d1117", bar="#161b22", line="#30363d", text="#e6edf3", dim="#9198a1",
                 blue="#58a6ff", solid="#1f6feb"),
}
W = 410
# accent name: theme -> (strong, soft fill)
ACCENTS = {
    "blue": dict(light=("#0969da", "#ddf4ff"), dark=("#58a6ff", "#12263f")),
    "orange": dict(light=("#bc4c00", "#fff1e5"), dark=("#ffa657", "#3a2110")),
    "teal": dict(light=("#0f766e", "#d5f5f0"), dark=("#2dd4bf", "#0c302d")),
    "purple": dict(light=("#8250df", "#f3eaff"), dark=("#bc8cff", "#291b45")),
    "pink": dict(light=("#bf3989", "#ffeaf5"), dark=("#ff7eb6", "#3d1730")),
}


def text(x, y, s, fill, size=13, weight=400, anchor="start", font=SANS):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{font}" xml:space="preserve">{escape(s)}</text>')


def panel(name, theme, h, title, body):
    c = THEMES[theme]
    (OUT / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h + 8}" role="img"><title>{escape(title)}</title>'
        f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="8" fill="{c["bg"]}" stroke="{c["line"]}"/>'
        + "".join(body) + "</svg>\n", encoding="utf-8")


def graph(theme):
    c, b, cx, cy = THEMES[theme], [], 205, 150
    nodes = [(66, 56, 33, "VinFast", "WORKS_AT", "orange"), (48, 156, 33, "DreamAI", "RESEARCHES_AT", "teal"),
             (76, 250, 33, "HUST", "STUDIED_AT", "purple"), (344, 56, 33, "AAAI 27", "PUBLISHED_AT", "pink"),
             (362, 156, 33, "EACL 27", "PUBLISHED_AT", "pink"), (334, 250, 33, "KBS 25", "PUBLISHED_AT", "pink")]
    for x, y, r, _, rel, _ in nodes:
        d = hypot(x - cx, y - cy)
        ux, uy = (x - cx) / d, (y - cy) / d
        x1, y1, x2, y2 = cx + ux * 38, cy + uy * 38, x - ux * r, y - uy * r
        b.append(f'<path d="M{x1:.1f} {y1:.1f} {x2:.1f} {y2:.1f}" stroke="{c["dim"]}" stroke-opacity=".6"/>')
        mx, my, w = (x1 + x2) / 2, (y1 + y2) / 2, len(rel) * 5.1 + 6
        b.append(f'<rect x="{mx-w/2:.1f}" y="{my-7:.1f}" width="{w:.1f}" height="14" fill="{c["bg"]}"/>')
        b.append(text(round(mx, 1), round(my + 3, 1), rel, c["dim"], 8, 500, "middle", MONO))
    for x, y, r, label, _, accent in nodes:
        strong, soft = ACCENTS[accent][theme]
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{soft}" stroke="{strong}" stroke-width="1.5"/>')
        b.append(text(x, y + 4, label, c["text"], 12, 600, "middle"))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c["solid"]}"/>')
    b.append(text(cx, cy + 5, "Thanh", "#ffffff", 16, 700, "middle"))
    panel("graph", theme, 300, "Knowledge graph: Thanh works at VinFast, researches at DreamAI, studied at HUST, "
          "published at AAAI 2027, EACL 2027 and KBS 2025", b)


def shell(theme):
    c = THEMES[theme]
    b = [f'<path d="M1 34V8.500a7.500 7.500 0 0 1 7.500-7.500H{W-8.5}a7.500 7.500 0 0 1 7.500 7.500V34Z" fill="{c["bar"]}"/>'
         f'<path d="M1 34.500H{W-1}" stroke="{c["line"]}"/>', text(16, 22, "cypher-shell", c["dim"], 12, 500, font=MONO)]
    b += [text(16, 62, "MATCH", c["blue"], 12.5, 600, font=MONO), text(64, 62, '(p:Person {name: "Thanh"})', c["text"], 12.5, font=MONO),
          text(16, 82, "RETURN", c["blue"], 12.5, 600, font=MONO), text(72, 82, "p;", c["text"], 12.5, font=MONO),
          f'<path d="M16 98.500H{W-16}" stroke="{c["line"]}"/>']
    rows = [("role", "AI Engineer, VinFast", "orange"), ("research", "DreamAI Team", "teal"),
            ("focus", "Knowledge distillation", "blue"), ("", "Quantization, LLM agents", "blue"),
            ("queries", "Text-to-Cypher, SQL, SPARQL", "purple"), ("papers", "AAAI 2027, EACL 2027, KBS 2025", "pink")]
    for i, (k, v, accent) in enumerate(rows):
        y = 124 + i * 23
        b += [text(16, y, k, ACCENTS[accent][theme][0], 12.5, 600, font=MONO), text(98, y, v, c["text"], 12.5, font=MONO)]
    b += [text(16, 278, "1 row", c["dim"], 12, font=MONO),
          f'<rect x="60" y="267" width="8" height="14" fill="{c["blue"]}"><animate attributeName="opacity" '
          'values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.2s" repeatCount="indefinite"/></rect>']
    panel("shell", theme, 300, "Cypher query result: AI Engineer at VinFast, researcher at DreamAI Team, focus on "
          "knowledge distillation, quantization and LLM agents", b)


CARDS = {
    "coa-cypher": ("CoA-Cypher", "EACL 2027", ["Five LLM agents that turn questions into Cypher", "and repair queries from execution feedback."],
                   ["Analyzer", "Decomposer", "Generator", "Critic", "Verifier"], (3, 2), "teal"),
    "lifemate": ("LifeMate", "Zalo AI Challenge 2026", ["Offline Vietnamese voice assistant that calls", "phone app functions, under 6B parameters."],
                 ["Speech", "Find apps", "Pick step", "Run"], (3, 2), "orange"),
    "hotel-reviews": ("Hotel Review Summarization", "QLoRA", ["Summaries of large-scale hotel reviews", "across six aspects."],
                      ["Reviews", "Classify", "Retrieve", "Summarize"], None, "pink"),
    "legal-chatbot": ("Vietnamese Legal Chatbot", "RAG", ["Legal question answering with hybrid search", "(Qdrant and BM25) and cross-encoder reranking."],
                      ["Refine", "Search", "Rerank", "Answer"], None, "purple"),
}


def card(name, theme):
    c = THEMES[theme]
    title, tag, desc, steps, loop, accent = CARDS[name]
    strong, soft = ACCENTS[accent][theme]
    b = [text(18, 32, title, strong, 16, 700), text(W - 18, 31, tag, c["dim"], 11.5, 500, "end")]
    b += [text(18, 57 + 19 * i, d, c["text"], 13) for i, d in enumerate(desc)]
    gap, y = 14, 104
    w = (W - 36 - gap * (len(steps) - 1)) / len(steps)
    size = 10.5 if len(steps) < 5 else 9.5
    for i, s in enumerate(steps):
        x = 18 + i * (w + gap)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="6" fill="{soft}" stroke="{strong}" stroke-opacity=".55"/>')
        b.append(text(round(x + w / 2, 1), y + 18, s, c["text"], size, 600, "middle"))
        if i:
            b.append(f'<path d="M{x-gap+2:.1f} {y+14}H{x-3:.1f}m-4-3.500 4 3.500-4 3.500" fill="none" stroke="{c["dim"]}" stroke-width="1.3"/>')
    if loop:
        a, z = (18 + i * (w + gap) + w / 2 for i in loop)
        b.append(f'<path d="M{a:.1f} {y+29}v13H{z:.1f}v-10m-3.500 4 3.500-4 3.500 4" fill="none" stroke="{c["dim"]}" stroke-width="1.3"/>')
    panel(name, theme, 160, f"{title}: {' '.join(desc)}", b)


for t in THEMES:
    graph(t)
    shell(t)
    for n in CARDS:
        card(n, t)
