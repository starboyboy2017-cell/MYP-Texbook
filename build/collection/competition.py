# -*- coding: utf-8 -*-
"""
Competition topic generator — Collection Abacus Mental Math.
Usage:
  python competition.py N{n} [--count 50] [--seed 1234] [--outdir DIR] [--check] [--cert]
 n: 6..10 (competition starts at Level 6). Deterministic with --seed.
Outputs:
  output/competition/Abacus-Mental-Math-N{n}-Competition-Paper.pdf      (participant copy)
  output/competition/Abacus-Mental-Math-N{n}-Competition-Jury-Key.pdf   (jury only)
  output/competition/competition-N{n}-seed{seed}.json                    (manifest)
No e-mail, no approval claims, logo reserved — same rules as the collection.
"""
import sys, os, json, argparse, random, re, math
from decimal import Decimal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets"))
import theme
from theme import INK, TEAL, SUN, TERRA, CREAM, PARCH, FOREST, STONE, LEVEL_DOM
from reportlab.lib.pagesizes import A4
PAGE_W, PAGE_H = A4
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.platypus.tableofcontents import TableOfContents
import docgen
from docgen import *
import excore
from build_student import TOCDoc, TOCMarker

LEVEL_CLASS_POOL = {
    6: ["MIXED", "MUL", "DIV"],
    7: ["DEC", "MUL", "DIV", "MIXED"],
    8: ["SQUARE", "PROP", "DEC", "MUL", "MIXED"],
    9: ["POW", "STD", "DEC", "PROP", "MUL"],
    10: ["ROOT", "SQUARE", "STD", "POW", "DEC"],
}
TIER_SPLIT = [("E", 0.4), ("C", 0.4), ("D", 0.2)]

def tiers_for(count):
    e = max(1, round(count * 0.4)); c = max(1, round(count * 0.4)); d = count - e - c
    return ["E"] * e + ["C"] * c + ["D"] * d

def gen_items(rng, n, count):
    pool = LEVEL_CLASS_POOL[n]
    tiers = tiers_for(count)
    items, seen, guard = [], set(), 0
    while len(items) < count and guard < count * 60:
        guard += 1
        idx = len(items)
        palier = tiers[idx]
        cls = pool[rng.randrange(len(pool))]
        p = excore.gen_problem(rng, cls, n, palier)
        if p is None:
            continue
        stim, ans_disp, ans_dec, op = p
        key = (cls, stim)
        if key in seen:
            continue
        seen.add(key)
        items.append({"id": f"N{n:02d}-CP{len(items)+1:02d}", "class": cls, "palier": palier,
                      "stimulus": stim, "answer": ans_disp})
    return items

def gen_anzan(rng, n, count):
    """Anzan sequences for the jury: start + 5 ops (n>=9: 6 ops). Integers, always positive."""
    hi = {6: 99, 7: 199, 8: 499, 9: 999, 10: 9999}[n]
    steps = 5 if n < 9 else 6
    seqs = []
    for i in range(count):
        guard = 0
        while True:
            guard += 1
            if guard > 200:
                raise RuntimeError("anzan generation stuck")
            cur = rng.randint(hi // 4, hi // 2)
            terms = [str(cur)]
            run = Decimal(cur)
            ok = True
            for _ in range(steps):
                op = "+" if rng.random() < 0.55 else "−"
                d = rng.randint(2, max(3, hi // 6))
                run = run + d if op == "+" else run - d
                if run < 5 or run > hi * 2:
                    ok = False; break
                terms.append(f"{op} {d}")
            if ok:
                seqs.append({"id": f"N{n:02d}-CA{i+1:02d}", "terms": terms, "total": str(int(run))})
                break
    return seqs

# ============================================================ PDF pages
def paper_cover(n, dom):
    light = theme.ACCENT_LIGHT[n]
    fs = [NextPageTemplate("body")]
    fs.append(P('<font face="Sans-Bold" size=8 color="#155E75">ABACUS MENTAL MATH CENTER OF BENIN — SUJET DE COMPÉTITION · COMPETITION PAPER</font>'))
    fs.append(Spacer(1, 2))
    fs.append(P(f'<font face="Sans-Bold" size=21 color="#22303A">Compétition d’abacus — Niveau {n}</font>'))
    fs.append(P(f'<font face="Serif-Italic" size=12 color="#3A3A30">Abacus competition — Level {n}</font>'))
    fs.append(HRule(PAGE_W-2*M, HexColor(dom), 2.2, 5))
    fs.append(Spacer(1, 4))
    rows = [
        ("Centre · Centre", "[NOM DU CENTRE · CENTRE NAME]"),
        ("Date · Date", "[JJ/MM/AAAA · DD/MM/YYYY]"),
        ("Heure · Time", "[__ h __] — épreuve unique, arrivée 30 min avant · single event, arrival 30 min before"),
        ("Lieu · Venue", "[SALLE · ROOM]"),
        ("Candidat · Candidate", "Nom · Name : ______________________  Prénom · First name : ____________________"),
        ("", "Classe · Class : ____________  N° de centre · Centre no. : ________  Signature : ____________"),
    ]
    t = Table([[P(f"<b>{a}</b>", "cell"), P(b, "cell")] for a, b in rows], colWidths=[(PAGE_W-2*M)*0.30, (PAGE_W-2*M)*0.70])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.35,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(0,-1),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),
                           ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    fs.append(t)
    fs.append(Spacer(1, 8))
    fs.append(P("<b>Règles de l’épreuve · Event rules</b>", "body-sm"))
    rules = [
        ("Épreuve 1 — Abacus (10 minutes)", "Pose les calculs sur ton abacus ; écris chaque réponse dans la case. · Set the calculations on your abacus; write each answer in the box."),
        ("Épreuve 2 — Anzan (10 minutes)", "Le jury lit chaque série une seule fois ; calcule sur ton abacus imaginé ; écris ton total. · The jury reads each series once; calculate on your imagined abacus; write your total."),
        ("Épreuve 3 — Flash (5 minutes)", "Le jury relit chaque série rapidement ; une seule écoute ; écris ton total. · The jury re-reads each series quickly; one listen only; write your total."),
        ("Notation · Marking", "1 point par réponse correcte ; égalité départagée au temps le plus court (épreuves 1 et 3). · 1 point per correct answer; ties separated on fastest time (Events 1 and 3)."),
        ("Matériel · Materials", "Abacus (épreuve 1 uniquement), crayon, brouillon fourni, montre interdite, téléphone éteint. · Abacus (Event 1 only), pencil, provided scrap paper, watches forbidden, phone off."),
        ("Le silence est la règle · Silence is the rule", "Aucune question après le top départ ; lever le doigt pour signaler un problème de matériel uniquement. · No questions after the start; raise your hand only for equipment problems."),
    ]
    for fr, en in rules:
        box = [P(f"<b>{fr}</b>", "body-sm"), P(f"<font size=8 color='#6E6E60'><i>{en}</i></font>", "body-sm")]
        fs.append(colored_box(box, HexColor("#FBF7EF"), HexColor("#C9C0AC"), PAGE_W-2*M, radius=6))
        fs.append(Spacer(1, 3))
    return fs

def item_grid(items, start, end, cols=2):
    """Blank answer grid for the paper (participant copy)."""
    rows = []
    chunk = items[start:end]
    for i in range(0, len(chunk), cols):
        row = []
        for it in chunk[i:i+cols]:
            row.append(P(f"<font face='Mono' size=6.5 color='#8A8A7A'>{it['id']}</font><br/><b>{it['stimulus']} =</b> ______________", "cell"))
        rows.append(row)
    t = Table(rows, colWidths=[(PAGE_W-2*M)/cols]*cols)
    t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),9),("BOTTOMPADDING",(0,0),(-1,-1),9),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    return t

def item_key(items, start, end, cols=3):
    cells = [f"<font face='Mono' size=6.8>{it['id']}</font>  <b>{it['answer']}</b>" for it in items[start:end]]
    rows = [cells[i:i+cols] for i in range(0, len(cells), cols)]
    for r in rows:
        while len(r) < cols:
            r.append("")
    t = Table([[Paragraph(c, ST["cell"]) for c in r] for r in rows], colWidths=[(PAGE_W-2*M)/cols]*cols)
    t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    return t

def build_paper(n, items, anzan, out, seed=None):
    dom = LEVEL_DOM[n]
    tmp = out + ".tmp"
    doc = TOCDoc(tmp, title=f"Compétition Niveau {n} — Sujet · Competition Level {n} — Paper")
    body_tpl = docgen.make_body_template(doc, f"Compétition — Niveau {n} · Sujet · Paper", "", dom, f"Compétition Niveau {n} — Sujet · Paper")
    doc.addPageTemplates([body_tpl])
    story = []
    story += paper_cover(n, dom)
    story.append(PageBreak())
    n_ab, n_ans, n_fl = len(items[:len(items)*3//5]), len(anzan), len(items[len(items)*3//5:])
    abacus_items, flash_items = items[:len(items)*3//5], items[len(items)*3//5:]
    story.append(P('<font size=15 color="#22303A"><b>Épreuve 1 — Abacus (10 minutes)</b></font>'))
    story.append(P("<font size=8.5 color='#6E6E60'><i>Pose les calculs sur l'abacus ; écris le résultat dans la case. · Set on the abacus; write the answer in the box.</i></font>", "body-sm"))
    story.append(Spacer(1, 4))
    story.append(item_grid(abacus_items, 0, len(abacus_items), cols=2))
    story.append(PageBreak())
    story.append(P('<font size=15 color="#22303A"><b>Épreuve 2 — Anzan (10 minutes)</b></font>'))
    story.append(P("<font size=8.5 color='#6E6E60'><i>Le jury lit chaque série une seule fois. Calcule sur ton abacus imaginé. Écris le total. · The jury reads each series once. Calculate on your imagined abacus. Write the total.</i></font>", "body-sm"))
    story.append(Spacer(1, 6))
    rows = [[P(f"<b>{it['id']}</b>", "cell"), P("___________________________", "cell")] for it in anzan]
    t = Table(rows, colWidths=[(PAGE_W-2*M)*0.22, (PAGE_W-2*M)*0.78])
    t.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),5.5),("BOTTOMPADDING",(0,0),(-1,-1),5.5),("LINEBELOW",(0,0),(-1,-1),0.4,HexColor("#E2D9C6"))]))
    story.append(t)
    story.append(PageBreak())
    story.append(P('<font size=15 color="#22303A"><b>Épreuve 3 — Flash (5 minutes)</b></font>'))
    story.append(P("<font size=8.5 color='#6E6E60'><i>Relecture rapide par le jury ; une seule écoute ; réponse en ligne. · Rapid re-reading by the jury; one listen only; answer on the line.</i></font>", "body-sm"))
    story.append(Spacer(1, 4))
    story.append(item_grid(flash_items, 0, len(flash_items), cols=2))
    story.append(Spacer(1, 16))
    story.append(P("<b>Cadre réservé au jury · Jury box only</b> — à remplir après la délibération · to be completed after deliberation", "body-sm"))
    rows = [[P("Épreuve 1 · Event 1", "cell"), P("/ " + str(len(abacus_items)), "cell")],
            [P("Épreuve 2 · Event 2", "cell"), P("/ " + str(len(anzan)), "cell")],
            [P("Épreuve 3 · Event 3", "cell"), P("/ " + str(len(flash_items)), "cell")],
            [P("<b>Total</b>", "cell-b"), P("<b>/ " + str(len(items) + len(anzan)) + "</b>", "cell-b")],
            [P("Classement · Rank", "cell"), P("", "cell")]]
    t = Table(rows, colWidths=[(PAGE_W-2*M)*0.4, (PAGE_W-2*M)*0.6])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.4,HexColor("#C9C0AC")),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    story.append(t)
    doc.build(story)
    os.replace(tmp, out)

def build_jury(n, items, anzan, out, seed=None):
    dom = LEVEL_DOM[n]
    tmp = out + ".tmp"
    doc = TOCDoc(tmp, title=f"Compétition Niveau {n} — Corrigé jury · Jury key")
    body_tpl = docgen.make_body_template(doc, f"JURY — Compétition Niveau {n} · Corrigé · Key", "", dom, f"Compétition Niveau {n} — Corrigé jury · Jury key")
    doc.addPageTemplates([body_tpl])
    story = []
    story.append(P('<font size=17 color="#C0392B"><b>CORRIGÉ JURY — ne pas distribuer · JURY KEY — not for distribution</b></font>'))
    story.append(P(f"Compétition Niveau {n} · Competition Level {n} · seed {seed}", "body-sm"))
    story.append(HRule(PAGE_W-2*M, HexColor(dom), 1.4, 4))
    story.append(P("<b>Fiche organisateur · Organiser card</b>", "body-sm"))
    org = [
        "Salle : tables séparées, silence absolu, ventilation, pas de téléphone · Venue: desks apart, absolute silence, ventilation, no phones",
        "Matériel : sujets scellés, crayons, brouillon, chronomètre visible, sifflet · Materials: sealed papers, pencils, scrap paper, visible timer, whistle",
        "Jury : 1 président + 2 surveillants formés + 1 correcteur rapporteur · Jury: 1 president + 2 trained invigilators + 1 marking rapporteur",
        "Barème : 1 point par réponse · Tie-break : temps le plus court · Marking: 1 point per answer · Tie-break: fastest time",
        "Après : certificats du centre (voir modèle), photo de groupe, aucun corrigé affiché avant la cérémonie · After: centre certificates (see model), group photo, no key shown before the ceremony",
    ]
    for o in org:
        story.append(P(f"☐ {o}", "body-sm"))
    story.append(Spacer(1, 6))
    story.append(P("<b>Lecture des séries (Épreuves 2 et 3) · Reading the series (Events 2 and 3)</b>", "body-sm"))
    story.append(P("Débit : 1 nombre toutes les 4 secondes (épreuve 2), 1 nombre toutes les 2 secondes (épreuve 3). Répéter chaque nombre une fois seulement si un élève lève le doigt pour incident de matériel. · Pace: one number every 4 seconds (Event 2), one every 2 seconds (Event 3). Repeat a number only if a pupil raises a hand for an equipment incident.", "body-sm"))
    story.append(Spacer(1, 4))
    story.append(P('<font size=13 color="#155E75"><b>Corrigé — Épreuve 1 et Épreuve 3</b></font>'))
    abacus_items, flash_items = items[:len(items)*3//5], items[len(items)*3//5:]
    story.append(P("<b>Épreuve 1 — Abacus</b>", "body-sm"))
    story.append(item_key(abacus_items, 0, len(abacus_items), cols=3))
    story.append(P("<b>Épreuve 3 — Flash</b>", "body-sm"))
    story.append(item_key(flash_items, 0, len(flash_items), cols=3))
    story.append(PageBreak())
    story.append(P('<font size=13 color="#6A4C93"><b>Épreuve 2 — Anzan : séquences et totaux</b></font>'))
    story.append(P("Le jury lit ; ne jamais afficher cette page aux candidats. · The jury reads; never show this page to candidates.", "body-sm"))
    rows = [[P("<b>ID</b>", "cell-b"), P("<b>Séquence · Sequence</b>", "cell-b"), P("<b>Total</b>", "cell-b")]]
    for it in anzan:
        rows.append([P(f"<font face='Mono' size=7>{it['id']}</font>", "cell"), P("  ".join(it["terms"]), "cell"), P(f"<b>{it['total']}</b>", "cell-b")])
    t = Table(rows, colWidths=[(PAGE_W-2*M)*0.14, (PAGE_W-2*M)*0.66, (PAGE_W-2*M)*0.20], repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.3,HexColor("#E2D9C6")),
                           ("BACKGROUND",(0,0),(-1,0),HexColor("#EDE6D6")),
                           ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]))
    story.append(t)
    story.append(PageBreak())
    story.append(P('<font size=15 color="#22303A"><b>Modèle de certificat · Certificate model</b></font>'))
    cert = "ABACUS MENTAL MATH CENTER OF BENIN — COMPÉTITION · Le jury certifie que [NOM] a obtenu [LA [1re / 2e / 3e] PLACE] au Niveau {n} (édition {yr}). Signature du président du jury. — This certificate attests [NAME]'s [1st / 2nd / 3rd] place at Level {n} ({yr} edition). Signature of the jury president. Ce certificat est une reconnaissance interne du centre ; il ne constitue ni un diplôme d'État, ni un diplôme de l'IBO, ni une certification professionnelle. · This is an internal centre recognition; neither a State diploma, nor an IBO diploma, nor a professional certification.".format(n=n, yr="2026")
    story.append(Spacer(1, 8))
    story.append(colored_box([P(cert, "body-sm")], HexColor("#FFF9E6"), HexColor("#C9A227"), PAGE_W-2*M, radius=12))
    story.append(Spacer(1, 12))
    story.append(P("<b>Calendrier de compétition — rappel 12 semaines · 12-week competition calendar — reminder</b>", "body-sm"))
    cal = [("1", "Diagnostic + la règle des 80 % · Diagnostic + the 80% rule"), ("2–3", "Directs et Amis en vitesse · Directs and Friends at speed"), ("4–5", "Amis mixtes ; anzan yeux ouverts · Mixed Friends; anzan eyes open"), ("6–7", "× et ÷ ; anzan yeux fermés · × and ÷; anzan eyes closed"), ("8", "Séries de 20 ; gestion du temps · 20-number series; time management"), ("9", "Épreuve blanche conditions réelles · Mock under real conditions"), ("10–11", "Remédiation ciblée ; répétition générale · Targeted remediation; dress rehearsal"), ("12", "Semaine officielle — repos et confiance · Official week — rest and confidence")]
    for w, c in cal:
        story.append(P(f"<b>Semaine {w}</b> — {c}", "body-sm"))
    story.append(Spacer(1, 8))
    story.append(P("<b>Modèle d'attestation individuelle (à éditer par le centre) · Individual attestation model (centre edits)</b>", "body-sm"))
    story.append(P("Le centre atteste que [NOM] a participé à la Compétition Niveau {n} (édition 2026), épreuve [Abacus / Anzan / Flash], score : [X]/[TOTAL]. — The centre attests that [NAME] took part in the Level {n} Competition (2026 edition), [Abacus / Anzan / Flash] event, score: [X]/[TOTAL].", "body-sm"))
    doc.build(story)
    os.replace(tmp, out)

def build_cert(n, out):
    dom = LEVEL_DOM[n]
    tmp = out + ".tmp"
    doc = TOCDoc(tmp, title=f"Certificat Compétition Niveau {n} · Certificate")
    body_tpl = docgen.make_body_template(doc, f"Certificat — Compétition Niveau {n}", "", dom, "Certificat de compétition · Competition certificate")
    doc.addPageTemplates([body_tpl])
    story = []
    story.append(Spacer(1, 30))
    story.append(P('<font face="Sans-Bold" size=11 color="#C9A227">A B A C U S   M E N T A L   M A T H   C E N T E R   O F   B E N I N</font>', "white"))
    story.append(Spacer(1, 6))
    story.append(P('<font face="Sans-Bold" size=30 color="#22303A">CERTIFICAT</font>', "title"))
    story.append(HRule(PAGE_W-2*M, HexColor("#C9A227"), 2.4, 6))
    story.append(Spacer(1, 10))
    story.append(P(f'<font face="Serif-Italic" size=15 color="#3A3A30">Compétition d’abacus — Niveau {n} · Abacus competition — Level {n}</font>', "body"))
    story.append(Spacer(1, 18))
    story.append(P("Le jury certifie que · The jury certifies that", "body"))
    story.append(Spacer(1, 8))
    story.append(HRule(PAGE_W-2*M-160, HexColor("#C9C0AC"), 1.0, 8))
    story.append(Spacer(1, 4))
    story.append(P("<b>a obtenu · has obtained</b>", "body"))
    story.append(Spacer(1, 6))
    story.append(P('<font face="Sans-Bold" size=17 color="#22303A">[ LA 1ʳᵉ / 2ᵉ / 3ᵉ PLACE · 1st / 2nd / 3rd place ]</font>', "white"))
    story.append(Spacer(1, 18))
    story.append(P("Signature du président du jury et cachet du centre · Jury president’s signature and centre stamp", "body"))
    story.append(Spacer(1, 26))
    story.append(HRule(220, HexColor("#C9C0AC"), 1.0, 8))
    story.append(Spacer(1, 10))
    story.append(P("<font size=8 color='#6E6E60'>Ce certificat atteste une reconnaissance interne du centre ; il ne constitue ni un diplôme d'État, ni un diplôme de l'IBO, ni une certification professionnelle. · This certificate attests an internal centre recognition; neither a State diploma, nor an IBO diploma, nor a professional certification.</font>", "body-sm"))
    doc.build(story)
    os.replace(tmp, out)

# ============================================================ verification
def verify_items(items, anzan):
    """Identity checks via Decimal (no abacus simulation). Returns (ok, checked, skipped)."""
    ok, skipped = 0, 0
    for it in items:
        cls, stim, ans = it["class"], it["stimulus"], it["answer"]
        try:
            if cls in ("DIRECT", "SMALL", "BIG", "MIXED"):
                m = re.match(r"^(-?[\d.]+) ([+−]) (-?[\d.]+)$", stim)
                if not m: skipped += 1; continue
                a, op, b = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
                exp = a + b if op == "+" else a - b
                assert Decimal(ans) == exp
            elif cls == "MUL":
                m = re.match(r"^(\d+) × (\d+)$", stim); a, b = int(m.group(1)), int(m.group(2)); assert int(ans) == a * b
            elif cls == "DIV":
                m = re.match(r"^(\d+) ÷ (-?\d+)$", stim); a, b = int(m.group(1)), int(m.group(2)); assert int(ans) == a // b and a % b == 0
            elif cls == "DEC":
                m = re.match(r"^([\d.]+) ([+−]) ([\d.]+)$", stim)
                a, op, b = Decimal(m.group(1)), m.group(2), Decimal(m.group(3))
                exp = a + b if op == "+" else a - b
                assert Decimal(ans) == exp
            elif cls == "SQUARE":
                n = int(stim[:-1]); assert int(ans) == n * n
            elif cls == "POW":
                m = re.match(r"^(\d+)\^(\d+)$", stim); assert int(ans) == int(m.group(1)) ** int(m.group(2))
            elif cls == "ROOT":
                n = int(stim[1:]); r = int(ans); assert r * r == n
            elif cls == "PROP":
                m = re.match(r"^(\d+)% de (\d+)$", stim)
                p, base = Decimal(m.group(1)), Decimal(m.group(2))
                assert Decimal(ans) == (base * p / 100).quantize(Decimal(1))
            else:
                skipped += 1; continue
            ok += 1
        except Exception:
            print(f"VERIFY MISMATCH {it['id']}: {stim} -> {ans}", flush=True)
            return False, ok, skipped
    for it in anzan:
        run = Decimal(it["terms"][0])
        for term in it["terms"][1:]:
            op, d = term.split(" ")[0], Decimal(term.split(" ")[1])
            run = run + d if op == "+" else run - d
        if Decimal(it["total"]) != run:
            print(f"VERIFY MISMATCH {it['id']}: anzan total {it['total']} != {run}", flush=True)
            return False, ok, skipped
        ok += 1
    return True, ok, skipped

def main():
    ap = argparse.ArgumentParser(description="Competition topic generator — Collection Abacus Mental Math")
    ap.add_argument("level", help="N6..N10 (competition starts at Level 6)")
    ap.add_argument("--count", type=int, default=50, help="total abacus items (Épreuve 1 + Épreuve 3), 10..100")
    ap.add_argument("--seed", type=int, default=None, help="deterministic seed (default: random)")
    ap.add_argument("--outdir", default=None)
    ap.add_argument("--check", action="store_true", help="re-verify all generated answers, exit non-zero on mismatch")
    ap.add_argument("--cert", action="store_true", help="also emit a printable certificate template PDF")
    args = ap.parse_args()
    m = re.match(r"^[Nn](\d{1,2})$", args.level.strip())
    if not m:
        ap.error("level must look like N6..N10")
    n = int(m.group(1))
    if n < 6 or n > 10:
        ap.error("competition is defined for levels 6..10")
    count = max(10, min(100, args.count))
    seed = args.seed if args.seed is not None else random.randrange(10**9)
    rng = random.Random(seed)
    items = gen_items(rng, n, count)
    anzan_count = max(8, count * 2 // 5)
    anzan = gen_anzan(rng, n, anzan_count)
    outdir = args.outdir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../output/competition")
    os.makedirs(outdir, exist_ok=True)
    paper = os.path.join(outdir, f"Abacus-Mental-Math-N{n:02d}-Competition-Paper.pdf")
    jury = os.path.join(outdir, f"Abacus-Mental-Math-N{n:02d}-Competition-Jury-Key.pdf")
    cert = os.path.join(outdir, f"Abacus-Mental-Math-N{n:02d}-Competition-Certificate.pdf")
    build_paper(n, items, anzan, paper, seed=seed)
    build_jury(n, items, anzan, jury, seed=seed)
    if args.cert:
        build_cert(n, cert)
    ok, checked, skipped = verify_items(items, anzan)
    manifest = {
        "event": f"competition-niveau-{n:02d}",
        "niveau": n,
        "seed": seed,
        "count_items": len(items),
        "count_anzan": len(anzan),
        "verified_ok": bool(ok),
        "verified_checked": checked,
        "verified_skipped": skipped,
        "files": {"paper": os.path.basename(paper), "jury_key": os.path.basename(jury)} | ({"certificate": os.path.basename(cert)} if args.cert else {}),
        "items": items + anzan,
    }
    with open(os.path.join(outdir, f"competition-N{n:02d}-seed{seed}.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"Niveau {n} · seed {seed} · {len(items)} items + {len(anzan)} anzan · verified={'OK' if ok else 'MISMATCH'} (checked {checked}, skipped {skipped})")
    print("paper:", paper)
    print("jury :", jury)
    if not ok:
        sys.exit(2)
    if args.check:
        print("--check: verification passed", flush=True)

if __name__ == "__main__":
    main()
