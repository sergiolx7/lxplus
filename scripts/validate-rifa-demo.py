import json
from pathlib import Path
from html.parser import HTMLParser
root = Path("rifa-demo")
html = (root / "index.html").read_text()
assert "SEM PAGAMENTOS REAIS" in html
assert 'id="admin"' not in html and 'adminBtn' not in html
assert 'localStorage' not in html
assert 'campanhas-demo.json' in html
for name in ("demoName","demoEmail","demoPhone","demoCpf"):
    assert f'id="{name}"' in html
data = json.loads((root / "campanhas-demo.json").read_text())
assert set(data) == {"campanhas"}
assert isinstance(data["campanhas"], list)
ids = set()
for c in data["campanhas"]:
    assert set(c) == {"id","name","desc","state","progress","image","highlight"}
    assert isinstance(c["id"], str) and c["id"] and c["id"] not in ids
    ids.add(c["id"])
    assert isinstance(c["name"], str) and 1 <= len(c["name"]) <= 90
    assert isinstance(c["desc"], str) and len(c["desc"]) <= 300
    assert c["state"] in ("Prévia","Rascunho","Encerrada")
    assert type(c["progress"]) in (int,float) and 0 <= c["progress"] <= 100
    assert c["image"] in ("","moto-demo")
    assert type(c["highlight"]) is bool
print("Public read-only demo validated")
