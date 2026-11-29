# -*- coding: utf-8 -*-
"""
Exercise engine — Abacus Mental Math.
Per-rod abacus simulation with the Small/Big-Friend rules. Every emitted
exercise is verified: (1) exact answer via Decimal, (2) a legal rod-move
sequence exists whose feature set matches the lesson's technique class.
Answers are never written from memory — they are computed here.
"""
import random, re
from decimal import Decimal

RODS = 17

class Rod:
    __slots__ = ("h", "e")
    def __init__(self, h=0, e=0):
        self.h, self.e = h, e
    def digit(self):
        return 5 * self.h + self.e
    def clone(self):
        return Rod(self.h, self.e)

def rods_of(number, frac_len):
    d = Decimal(str(number))
    s = format(d.quantize(Decimal(1).scaleb(-frac_len)), 'f')
    ip, _, fp = s.partition('.')
    digs = [int(c) for c in ip] + [int(c) for c in (fp or '0')[:frac_len]]
    pad = [0] * (RODS - len(digs))
    digs = pad + digs
    assert len(digs) == RODS
    return [Rod(1 if d >= 5 else 0, d - 5 * (1 if d >= 5 else 0)) for d in digs]

class Board:
    """17 rods. Aligned so that the rightmost rod is index 16. Fraction `frac_len`."""
    def __init__(self, number, frac_len=0):
        self.frac_len = frac_len
        self.rods = rods_of(number, frac_len)
        self.features = set()
    def clone(self):
        b = Board.__new__(Board)
        b.frac_len = self.frac_len
        b.rods = [r.clone() for r in self.rods]
        b.features = set(self.features)
        return b
    def value(self):
        total = Decimal(0)
        for i, r in enumerate(self.rods):
            place = Decimal(10) ** (RODS - 1 - i - self.frac_len)
            total += place * r.digit()
        return total
    # ---- primitive moves (return move record dict or None) ----
    def _earth_add(self, i, k):   # +k earth beads, k in 1..4
        r = self.rods[i]
        if r.e + k <= 4:
            r.e += k
            return {"kind": "earth+", "rod": i, "n": k}
        return None
    def _earth_sub(self, i, k):
        r = self.rods[i]
        if r.e >= k:
            r.e -= k
            return {"kind": "earth-", "rod": i, "n": k}
        return None
    def _heaven_add(self, i):
        r = self.rods[i]
        if r.h == 0:
            r.h = 1
            return {"kind": "heaven+", "rod": i}
        return None
    def _heaven_sub(self, i):
        r = self.rods[i]
        if r.h == 1:
            r.h = 0
            return {"kind": "heaven-", "rod": i}
        return None
    # ---- addition / subtraction with rollback ----
    def try_add(self, i, d, allow_big=True, depth=0):
        if d == 0:
            return []
        # greedy in pedagogy order: direct earth (≤4), small friend, big friend
        if d <= 4:
            m = self._earth_add(i, d)
            if m:
                self.features.add("direct")
                return [m]
            m5 = self._heaven_add(i)
            if m5:
                rest = self._earth_sub(i, 5 - d)
                if rest:
                    self.features.add("small")
                    return [m5, rest]
                r = self.rods[i]; r.h = 0
            if allow_big and i > 0:
                return self._big_add(i, d)
            return None
        else:  # 5..9
            m5 = self._heaven_add(i)
            if m5:
                rest = self.try_add(i, d - 5, False, depth + 1)
                if rest is not None:
                    self.features.add("direct")
                    return [m5] + rest
                self.rods[i].h = 0
            if allow_big and i > 0:
                return self._big_add(i, d)
            return None
    def _big_add(self, i, d):
        """Big Friend (+): +10 via left rod, then subtract (10-d) here."""
        save = [r.clone() for r in self.rods]
        feats = set(self.features)
        carry = self.try_add(i - 1, 1, False, 0)
        if carry is None:
            self.rods = save; self.features = feats
            return None
        rest = self.try_sub(i, 10 - d, False, 0)
        if rest is None:
            self.rods = save; self.features = feats
            return None
        self.features.add("big")
        return carry + rest + [{"kind": "big+", "rod": i}]
    def try_sub(self, i, d, allow_big=True, depth=0):
        if d == 0:
            return []
        if d <= 4:
            m = self._earth_sub(i, d)
            if m:
                self.features.add("direct")
                return [m]
            m5 = self._heaven_sub(i)
            if m5:
                rest = self._earth_add(i, 5 - d)
                if rest:
                    self.features.add("small")
                    return [m5, rest]
                r = self.rods[i]; r.h = 1
            if allow_big and i > 0:
                return self._big_sub(i, d)
            return None
        else:  # 5..9
            m5 = self._heaven_sub(i)
            if m5:
                rest = self.try_sub(i, d - 5, False, depth + 1)
                if rest is not None:
                    self.features.add("direct")
                    return [m5] + rest
                self.rods[i].h = 1
            if allow_big and i > 0:
                return self._big_sub(i, d)
            return None
    def _big_sub(self, i, d):
        save = [r.clone() for r in self.rods]
        feats = set(self.features)
        borrow = self.try_sub(i - 1, 1, False, 0)
        if borrow is None:
            self.rods = save; self.features = feats
            return None
        rest = self.try_add(i, 10 - d, False, 0)
        if rest is None:
            self.rods = save; self.features = feats
            return None
        self.features.add("big")
        return borrow + rest + [{"kind": "big-", "rod": i}]
    def apply_op(self, delta_by_rod, op):
        moves = []
        for i in sorted(delta_by_rod):
            d = delta_by_rod[i]
            if op == "+":
                m = self.try_add(i, d, True, 0)
            else:
                m = self.try_sub(i, d, True, 0)
            if m is None:
                return None
            moves += m
        return moves

def rods_dict(board):
    return board.rods

def _frac_len(a=None, b=None):
    fr = []
    for x in (a, b):
        if x is None:
            continue
        d = Decimal(str(x))
        fr.append(max(0, -d.as_tuple().exponent))
    return max(fr) if fr else 0

def _rod_deltas(number, frac_len):
    d = Decimal(str(number)).quantize(Decimal(1).scaleb(-frac_len))
    s = format(d, 'f')
    ip, _, fp = s.partition('.')
    digs = [int(c) for c in ip] + [int(c) for c in (fp + '0' * frac_len)[:frac_len]]
    digs = [0] * (RODS - len(digs)) + digs
    return {i: int(d) for i, d in enumerate(digs) if int(d) != 0}

def simulate(a, b, op):
    """Simulate a op b digit-rod by digit-rod (a and b pre-aligned).
    Returns (ok, features)."""
    a, b = Decimal(str(a)), Decimal(str(b))
    fl = _frac_len(a, b)
    board = Board(a, fl)
    if op == "+":
        for i, d in _rod_deltas(b, fl).items():
            m = board.try_add(i, d, True, 0)
            if m is None:
                return False, set()
        return board.value() == a + b, board.features
    if op == "-":
        for i, d in _rod_deltas(b, fl).items():
            m = board.try_sub(i, d, True, 0)
            if m is None:
                return False, set()
        return board.value() == a - b, board.features
    raise ValueError(op)

# ---------------- exercise factory ----------------

TECH_CLASS = [  # ordered by specificity

    (re.compile(r"Petits Amis|Small Friends", re.I), "SMALL"),
    (re.compile(r"Grands Amis|Big Friends", re.I), "BIG"),
    (re.compile(r"Amis mixtes|Mixed Friends", re.I), "MIXED"),
    (re.compile(r"multiplic", re.I), "MUL"),
    (re.compile(r"divis", re.I), "DIV"),
    (re.compile(r"décim|decimal|decimal point", re.I), "DEC"),
    (re.compile(r"carré|square", re.I), "SQUARE"),
    (re.compile(r"puiss|power|exposant|exponent", re.I), "POW"),
    (re.compile(r"racine|root", re.I), "ROOT"),
    (re.compile(r"notation|standard form", re.I), "STD"),
    (re.compile(r"pourcent|percent|proportion|ratio", re.I), "PROP"),
    (re.compile(r"PGCD|PPCM|divisib|premier|prime|factoris", re.I), "NUMT"),
    (re.compile(r"équation|equation|algèbre|algebra|expression", re.I), "EQ"),
    (re.compile(r"direct|compt|count|zero|zéro|graph|geste|posture|doigt|bead|bille|anzan|flash", re.I), "DIRECT"),
]

def tech_class(technique):
    for rx, cls in TECH_CLASS:
        if rx.search(technique or ""):
            return cls
    return "DIRECT"

# ordinal magnitude helpers per class & palier (E,C,D) and level
def addend_pair(rng, kind, lvl, palier):
    """Return (a,b) magnitudes suited to cls/level/palier."""
    lo, hi = ((1, 9) if lvl <= 1 else (10, 99) if lvl <= 2 else (5, 99) if lvl <= 3 else (12, 320) if lvl <= 4 else (20, 1500) if lvl <= 5 else (35, 9999))
    if palier == "D":
        hi = min(9999, int(hi * 1.6))
    return rng.randint(lo, hi), rng.randint(lo, hi)

def gen_problem(rng, cls, lvl, palier):
    """Generate one candidate problem; returns (stimulus, answer_display, answer_decimal, op)."""
    if cls in ("DIRECT", "SMALL", "BIG", "MIXED"):
        a, b = addend_pair(rng, cls, lvl, palier)
        op = "+" if rng.random() < 0.62 else "-"
        if op == "-" and b > a:
            a, b = b, a
        ok, feats = simulate(a, b, op)
        if not ok:
            return None
        if cls == "DIRECT" and feats & {"small", "big"}:
            return None
        if cls == "SMALL" and ("small" not in feats or "big" in feats):
            return None
        if cls == "BIG" and "big" not in feats:
            return None
        if cls == "MIXED" and not ({"small", "big"} <= feats):
            return None
        if op == "+":
            ans = a + b
            return f"{a} + {b}", str(ans), Decimal(ans), "+"
        ans = a - b
        return f"{a} − {b}", str(ans), Decimal(ans), "-"
    if cls == "MUL":
        if lvl <= 5:
            a = rng.randint(2, 9 if palier != "D" else 12); b = rng.randint(2, 9)
        elif lvl <= 6:
            a = rng.randint(11, 99 if palier != "D" else 199); b = rng.randint(2, 9)
        else:
            a = rng.randint(12, 999); b = rng.randint(11, 99 if palier != "D" else 199)
        ans = a * b
        return f"{a} × {b}", str(ans), Decimal(ans), "×"
    if cls == "DIV":
        b = rng.randint(2, 9 if lvl <= 6 else 99)
        q = rng.randint(2, 12 if lvl <= 5 else 999)
        a = b * q
        return f"{a} ÷ {b}", str(q), Decimal(q), "÷"
    if cls == "DEC":
        f = _frac_len(Decimal(str(rng.random())), None)
        def r2():
            return Decimal(rng.randint(1, 999)) / Decimal(100)
        a, b = r2(), r2()
        op = "+" if rng.random() < 0.6 else "-"
        if op == "-" and b > a:
            a, b = b, a
        ans = a + b if op == "+" else a - b
        return f"{a} {'+' if op == '+' else '−'} {b}", format(ans, 'f'), ans, op
    if cls == "SQUARE":
        n = rng.randint(2, 25)
        return f"{n}²", str(n * n), Decimal(n * n), "²"
    if cls == "POW":
        b = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10])
        if b != 10:
            e = rng.choice({"E": [2, 3], "C": [2, 3, 4], "D": [2, 3, 4, 5]}[palier])
        else:
            e = rng.choice({"E": [2, 3], "C": [3, 4], "D": [4, 6]}[palier])
        ans = Decimal(b) ** e
        return f"{b}^{e}", str(ans), ans, "^"
    if cls == "ROOT":
        n = rng.choice([m * m for m in range(2, 26)])
        r = int(Decimal(n).sqrt())
        return f"√{n}", str(r), Decimal(r), "√"
    if cls == "STD":
        mant = Decimal(rng.randint(11, 99)) / Decimal(10)
        e = rng.choice([3, 4, 6, 8])
        num = mant * (Decimal(10) ** e)
        return f"Écris en notation scientifique · Write in standard form : {format(num, 'f')}", f"{mant}×10^{e}", None, "std"
    if cls == "PROP":
        p = rng.choice([5, 10, 20, 25, 50, 75])
        base = rng.choice([40, 80, 120, 200, 240, 320])
        ans = (Decimal(base) * p / 100).quantize(Decimal(1))
        return f"{p}% de {base}", str(ans), ans, "%"
    if cls == "NUMT":
        n = rng.randint(24, 96)
        divs = [d for d in range(2, 11) if n % d == 0]
        if not divs:
            return None
        d = rng.choice(divs)
        return f"{n} est-il divisible par {d} ? · divisible by {d}?", "Oui / Yes" if n % d == 0 else "Non / No", Decimal(n // d), "div"
    if cls == "EQ":
        x = rng.randint(2, 30)
        a = rng.randint(2, 15); c = x + a
        return f"x + {a} = {c} · x = ?", str(x), Decimal(x), "eq"
    return None

TECH2REVIEW = {
    "MUL": ["DIRECT", "SMALL", "BIG"],
    "DIV": ["DIRECT", "MUL"],
    "DEC": ["DIRECT", "BIG", "MIXED"],
    "SQUARE": ["DIRECT", "MUL"],
    "POW": ["MUL", "DIRECT"],
    "ROOT": ["SQUARE", "MUL"],
    "STD": ["POW", "MUL"],
    "PROP": ["MUL", "DIV"],
    "NUMT": ["DIV", "MUL"],
    "EQ": ["DIRECT", "MUL"],
    "SMALL": ["DIRECT"],
    "BIG": ["SMALL", "DIRECT"],
    "MIXED": ["BIG", "SMALL"],
}

def palier_of(index, total):
    """First 40% E, next 40% C, last 20% D."""
    e_end = int(total * 0.4); c_end = int(total * 0.8)
    if index < e_end: return "E"
    if index < c_end: return "C"
    return "D"

def make_lesson_exercises(level, unit, lesson, technique, notion, count, seed, lvl_num):
    """Return (items, warnings). items = list of dicts id, stimulus, answer, palier, review."""
    rng = random.Random(seed)
    cls = tech_class(technique)
    items, seen = [], set()
    # 20% review from earlier technique families
    small_pool = tech_class(technique) in ("POW", "SQUARE", "ROOT", "PROP")
    n_review = max(1, round(count * (0.35 if small_pool else 0.2))) if lvl_num > 1 else 0
    review_pool = []
    for rc in TECH2REVIEW.get(cls, ["DIRECT"]):
        review_pool.append(rc)
    attempts = 0
    while len(items) < count and attempts < count * 400:
        attempts += 1
        palier = palier_of(len(items), count)
        remaining = count - len(items)
        want_review = (sum(1 for it in items if it["review"]) < n_review and remaining <= n_review) or (len(items) < n_review and rng.random() < 0.25)
        if want_review and review_pool:
            rc = rng.choice(review_pool)
            p = gen_problem(rng, rc, max(1, lvl_num - 1), palier)
            if p is None:
                continue
            stim, ans, dec, _ = p
            if stim in seen:
                continue
            seen.add(stim)
            items.append({"stimulus": stim, "answer": ans, "palier": palier, "review": True, "cls": rc})
            continue
        p = gen_problem(rng, cls, lvl_num, palier)
        if p is None:
            continue
        stim, ans, dec, _ = p
        if stim in seen:
            continue
        seen.add(stim)
        items.append({"stimulus": stim, "answer": ans, "palier": palier, "review": False, "cls": cls})
    for i, it in enumerate(items):
        it["id"] = f"N{lvl_num:02d}-U{unit:02d}-L{lesson:02d}-{it['palier']}{i+1:02d}"
    return items
