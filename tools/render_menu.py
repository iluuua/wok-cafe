#!/usr/bin/env python3
"""Inject menu accordion (categories with dish cards) from data/menu.json into index.html.
Позиции без фотографии на сайт не выводятся."""
import json, html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
menu = [m for m in json.loads((ROOT/"data"/"menu.json").read_text(encoding="utf-8")) if m["img"]]

cats = []
for m in menu:
    if m["category"] not in cats: cats.append(m["category"])

def price(n): return f"{n:,}".replace(",", " ") + " ₽"

def card(m):
    name = html.escape(m["name"])
    desc = f'<p class="dish-desc">{html.escape(m["desc"])}</p>' if m["desc"] else ""
    return (f'<article class="dish"><div class="dish-img"><img src="{m["img"]}" alt="{name}" loading="lazy" '
            f'width="720" height="541"></div><div class="dish-body"><h3>{name}</h3>{desc}'
            f'<div class="dish-meta"><span>{m["weight"]}</span><b>{price(m["price"])}</b></div></div></article>')

groups = []
for c in cats:
    items = [m for m in menu if m["category"] == c]
    groups.append(f'<details class="cat"><summary><span>{html.escape(c)}</span>'
                  f'<em>{len(items)}</em></summary><div class="dishes">' + "".join(card(m) for m in items) + '</div></details>')

doc = (ROOT/"index.html").read_text(encoding="utf-8")
doc = re.sub(r'(<div class="menu-groups" id="menu-groups">).*?(</div>\s*</div>\s*</section>)',
             lambda mm: mm.group(1) + "\n" + "\n".join(groups) + "\n" + mm.group(2), doc, count=1, flags=re.S)
doc = re.sub(r'(<p class="section-sub">)[^<]*(</p>)',
             lambda mm: (f'{mm.group(1)}{len(menu)} блюд в {len(cats)} категориях — нажмите на категорию, чтобы раскрыть. '
                         f'Меню доставки Яндекс Еды, обновлено 4 августа 2026; в зале блюда и цены могут отличаться.{mm.group(2)}'),
             doc, count=1)
(ROOT/"index.html").write_text(doc, encoding="utf-8")
print(f"injected {len(menu)} dishes in {len(cats)} groups")
