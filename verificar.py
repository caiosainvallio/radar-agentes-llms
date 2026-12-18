"""Verificações locais do conteúdo público. Usa apenas a biblioteca padrão."""
import csv
import datetime
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parent

def link_publico(url):
    u = urlparse(url)
    return u.scheme == "https" and "." in (u.hostname or "") and not u.username and not u.password

with (root / "_data/fontes.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len(set(r["url"] for r in rows)) > 0
for r in rows:
    assert r["ciclo"] in {"F", "A", "B", "C", "D", "R"}
    assert link_publico(r["url"])
    assert not r["url_da_amostra_quando_distinta"] or link_publico(r["url_da_amostra_quando_distinta"])
    assert all(not v.startswith(("=", "+", "-", "@")) for v in r.values())
print(len(rows), "fontes", dict(Counter(r["ciclo"] for r in rows)))
posts = sorted((root / "_posts").glob("*.md"))
assert posts and len({p.name[:10] for p in posts}) == len(posts)
for p in posts:
    datetime.date.fromisoformat(p.name[:10])
    assert p.name.endswith("-radar.md")
    s = p.read_text(encoding="utf-8")
    assert not any(mark in s for mark in ("{{", "{%", "<script", "<iframe", "javascript:", "file://"))
    pre, info, body = s.split("---\n", 2)
    assert not pre and "layout: boletim" in info.splitlines()
    assert all(re.search("^" + k + ': ".+"$', info, re.M) for k in ("title", "periodo", "intro"))
    assert re.findall(r"^## (.+)$", body, re.M) == ["Resumo executivo", "O que há de novo"], p.name
    summary, details = body.split("## O que há de novo", 1)
    assert summary.split("## Resumo executivo", 1)[1].strip() and details.strip()
    items = re.split(r"^### ", details, flags=re.M)[1:]
    assert len(items) <= 8
    for item in items:
        assert re.search(r"\*\*(Agir|Testar|Acompanhar)\*\*", item), item[:45]
        links = re.findall(r"\]\(([^)]+)\)", item)
        assert links and all(link_publico(url) for url in links)
    print(p.name, len(items), "itens")
