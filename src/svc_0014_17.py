"""Repo 0014 service 17 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0014_17 = "0014-17-processing-unit"

@dataclass
class Rec_0014_17:
    id: int
    name: str
    qty: int = 17
    price_cents: int = 1400
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0014_17)

class Proc_0014_17:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0014_17, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0014/17")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0014_17}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0014_17]:
        return self._c.get(rid)

def report_0014_17(recs: list) -> str:
    s = Proc_0014_17().summarize(recs)
    return f"repo=0014 mod=17 n={s['n']} gross={s['gross']}"
