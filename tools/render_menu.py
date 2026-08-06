#!/usr/bin/env python3
"""Inject menu pills and dish cards from data/menu.json into index.html (between MENU markers)."""
import json, html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
menu = json.loads((ROOT/"data"/"menu.json").read_text(encoding="utf-8"))

cats = []
for m in menu:
    if m["category"] not in cats: cats.append(m["category"])

def price(n): return f"{n:,}".replace(",", " ") + " ₽"

pills = ['<button class="pill is-active" data-cat="all" aria-pressed="true">Все</button>']
pills += [f'<button class="pill" data-cat="{html.escape(c)}" aria-pressed="false">{html.escape(c)}</button>' for c in cats]

cards = []
for m in menu:
    name, cat = html.escape(m["name"]), html.escape(m["category"])
    desc = f'<p class="dish-desc">{html.escape(m["desc"])}</p>' if m["desc"] else ""
    img = (f'<div class="dish-img"><img src="{m["img"]}" alt="{name}" loading="lazy" width="720" height="541"></div>'
           if m["img"] else '<div class="dish-img dish-img--ph"><span>Вок Кафе</span></div>')
    cards.append(f'''<article class="dish" data-cat="{cat}">{img}<div class="dish-body"><h3>{name}</h3>{desc}<div class="dish-meta"><span>{m["weight"]}</span><b>{price(m["price"])}</b></div></div></article>''')

doc = (ROOT/"index.html").read_text(encoding="utf-8")
doc = re.sub(r'(<div class="pills" id="pills">).*?(</div>)', lambda mm: mm.group(1) + "".join(pills) + mm.group(2), doc, flags=re.S)
doc = re.sub(r'(<div class="dishes" id="dishes">).*?(</div>\s*</div>\s*</section>)', lambda mm: mm.group(1) + "\n" + "\n".join(cards) + "\n" + mm.group(2), doc, count=1, flags=re.S)
(ROOT/"index.html").write_text(doc, encoding="utf-8")
print(f"injected {len(cards)} cards, {len(pills)} pills")
