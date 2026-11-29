# -*- coding: utf-8 -*-
"""Bilingual word problems — original, with computed answers."""
import random
from decimal import Decimal

T_ADD = [
    ("Ali a {a} billes ; il en gagne {b} à l'école. Combien en a-t-il en tout ?",
     "Ali has {a} beads; he wins {b} more at school. How many does he have altogether?",
     lambda a,b: a+b, "+"),
    ("Awa cueille {a} oranges le matin et {b} l'après-midi. Combien en a-t-elle en tout ?",
     "Awa picks {a} oranges in the morning and {b} in the afternoon. How many does she have in all?",
     lambda a,b: a+b, "+"),
    ("Le marché de Dantokpa reçoit {a} caisses de tomates lundi et {b} mardi. Combien de caisses en deux jours ?",
     "The Dantokpa market receives {a} crates of tomatoes on Monday and {b} on Tuesday. How many crates in two days?",
     lambda a,b: a+b, "+"),
    ("Dans l'étang de Sô, {a} poissons nagent avec {b} autres venus la veille. Combien de poissons en tout ?",
     "In the Sô pond, {a} fish swim with {b} others that arrived the day before. How many fish in all?",
     lambda a,b: a+b, "+"),
]
T_SUB = [
    ("Sènami a {a} gommettes ; elle en colle {b}. Combien lui en reste-t-il ?",
     "Sènami has {a} stickers; she uses {b}. How many are left?",
     lambda a,b: a-b, "-"),
    ("Le bus Dantokpa–Cadjèhoun transporte {a} passagers ; {b} descendent à Gbèdjromèdé. Combien restent-ils ?",
     "The Dantokpa–Cadjèhoun bus carries {a} passengers; {b} get off at Gbèdjromèdé. How many are left?",
     lambda a,b: a-b, "-"),
    ("Il y avait {a} mangues sur l'étal ; {b} ont été vendues. Combien en reste-t-il ?",
     "There were {a} mangoes on the stall; {b} were sold. How many remain?",
     lambda a,b: a-b, "-"),
]
T_MUL = [
    ("Chaque élève de la classe apporte {a} cahiers ; il y a {b} élèves. Combien de cahiers en tout ?",
     "Each pupil brings {a} exercise books; there are {b} pupils. How many exercise books altogether?",
     lambda a,b: a*b, "×"),
    ("Un sac de gari coûte {a} francs ; combien pour {b} sacs ?",
     "A bag of gari costs {a} francs; how much for {b} bags?",
     lambda a,b: a*b, "×"),
    ("Sur chaque tige du nouvel abacus, on a posé {a} billes ; il y a {b} tiges. Combien de billes en tout ?",
     "On each rod of the new abacus, {a} beads were set; there are {b} rods. How many beads altogether?",
     lambda a,b: a*b, "×"),
]
T_DIV = [
    ("Partage équitablement {a} mangues entre {b} amis. Combien chacun en reçoit-il ?",
     "Share {a} mangoes equally among {b} friends. How many does each receive?",
     lambda a,b: a//b, "÷"),
    ("Une classe de {b} élèves se partage {a} craies équitablement. Combien de craies par élève ?",
     "A class of {b} pupils shares {a} chalks equally. How many chalks per pupil?",
     lambda a,b: a//b, "÷"),
]

def gen_problems(n, seed, count=2):
    rng = random.Random(991_000 + seed)
    pools = list(T_ADD) + list(T_SUB)
    if n >= 5:
        pools += list(T_MUL) + list(T_DIV)
    items = []
    attempts = 0
    while len(items) < count and attempts < 200:
        attempts += 1
        t = rng.choice(pools)
        if t[3] == "+":
            a = rng.randint(12 if n >= 3 else 5, 400 if n >= 5 else 80)
            b = rng.randint(11 if n >= 3 else 4, 350 if n >= 5 else 70)
        elif t[3] == "-":
            a = rng.randint(20 if n >= 3 else 8, 400 if n >= 5 else 90)
            b = rng.randint(4, a - 2)
        elif t[3] == "×":
            a = rng.randint(3, 24); b = rng.randint(3, 12)
        else:
            b = rng.randint(3, 12); q = rng.randint(2, 15); a = b * q
        fr, en, fn, op = t
        ans = fn(a, b)
        items.append({"stimulus": f"{fr.format(a=a, b=b)}<br/><font size=8 color='#8A8A7A'><i>{en.format(a=a, b=b)}</i></font>",
                      "answer": str(ans),
                      "id": None})
    return items
