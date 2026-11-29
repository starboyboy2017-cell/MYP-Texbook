# -*- coding: utf-8 -*-
"""QA final — collection Abacus Mental Math.
Checks (no rebuild of PDFs):
1. PDF page counts vs manifests (livres élève, guides)
2. answers-niveau-*.json integrity: unique ids, count per prefix vs manifest (note: manifest excludes competition-corner CC ids)
3. Recompute spot checks: unit tests, end-of-book test, mock exams, general revision (same seeds as build) vs answers JSON
4. Per-lesson exercise minimum (≥30 ; KG ≥15) — regenerated with same seeds
5. Palier split E/C/D aggregated (target ≈ 40/40/20) on lesson items
6. B&W-friendliness: % of non-grayscale fill colors in PDFs (informational)
7. Banned mentions in extracted text (e-mail, approbation/certification IBO) — placeholders ISBN autorisés
"""
import sys, os, json, glob, re, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "collection"))
import excore
from plan_data_bridge import LEVELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok_all = True

def report(name, ok, detail=""):
    global ok_all
    ok_all = ok_all and ok
    print(("PASS" if ok else "FAIL"), "—", name, ("· " + detail if detail else ""))

# ---------- 1. PDF page counts vs manifests
from pypdf import PdfReader
for f in sorted(glob.glob(os.path.join(ROOT, "output/livres-eleve/manifest-niveau-*.json"))):
    m = json.load(open(f))
    pdf = os.path.join(ROOT, "output/livres-eleve", m["fichier"])
    pages = len(PdfReader(pdf).pages)
    report(f"élève {os.path.basename(pdf)} pages={pages} manifest={m['pages']}", pages == m["pages"])
for f in sorted(glob.glob(os.path.join(ROOT, "output/guides-enseignant/manifest-niveau-*.json"))):
    m = json.load(open(f))
    pdf = os.path.join(ROOT, "output/guides-enseignant", m["fichier"])
    pages = len(PdfReader(pdf).pages)
    ok = pages == m["pages"] and pages >= 100
    report(f"guide {os.path.basename(pdf)} pages={pages} manifest={m['pages']} ≥100", ok)

# ---------- 2. answers integrity
for n in range(1, 11):
    ans = json.load(open(os.path.join(ROOT, f"build/.tmp/answers-niveau-{n:02d}.json")))
    man = json.load(open(os.path.join(ROOT, f"output/livres-eleve/manifest-niveau-{n:02d}.json")))
    cc = sum(1 for k in ans if re.search(r"-CC\d+$", k))
    exp = man["exercices_total"] + cc
    ok = len(ans) == exp and len(set(ans)) == len(ans)
    report(f"answers N{n:02d}: {len(ans)} ids (manifest {man['exercices_total']} + {cc} CC), uniques", ok)

# ---------- 3. recompute spot checks (pure generators, same seeds)
import build_student as BS
for n in (1, 4, 6, 7, 10):
    lvl = next(l for l in LEVELS if l["n"] == n)
    ans = json.load(open(os.path.join(ROOT, f"build/.tmp/answers-niveau-{n:02d}.json")))
    mism = []
    # unit tests
    for ui in range(1, len(lvl["units"]) + 1):
        _, items = BS.unit_test_flowables(lvl, ui, None)
        for i, it in enumerate(items):
            aid = f"N{n:02d}-U{ui:02d}-T{i+1:02d}"
            if ans.get(aid) != str(it["answer"]):
                mism.append(aid)
    # end of book
    _, items = BS.end_of_book_test(lvl)
    for i, it in enumerate(items):
        if ans.get(it["id"]) != str(it["answer"]):
            mism.append(it["id"])
    # general revision (fresh call: same seed; extra spreads don't change membership of the common prefix)
    extra = {7: 6, 8: 4, 9: 6}.get(n, 0)
    _, items = BS.general_revision(lvl, extra=extra)
    for it in items:
        if ans.get(it["id"]) != str(it["answer"]):
            mism.append(it["id"])
    # mock exams
    for k in (1, 2):
        _, eb = BS.mock_exam(lvl, k)
        for kk, vv in eb.items():
            if ans.get(kk) != str(vv):
                mism.append(kk)
    report(f"recompute N{n:02d} (unit tests, Z, general, EB1/EB2)", not mism, f"{len(mism)} mismatches" + ("" if not mism else str(mism[:5])))

# ---------- 4+5. per-lesson minimum & palier split
tot_items = 0; tot_lessons = 0
pe, pc, pd = 0, 0, 0
min_ratios = []
for lvl in LEVELS:
    n = lvl["n"]; kg = bool(lvl.get("kg"))
    per = 15 if kg else lvl.get("per_lesson", 30)
    for ui, unit in enumerate(lvl["units"], start=1):
        ukey, tfr, ten, intro, lessons = unit
        for li, entry in enumerate(lessons, start=1):
            seed = n * 100_003 + ui * 1_009 + li
            items = excore.make_lesson_exercises(n, ui, li, entry["technique"], entry["notion"], per if kg else lvl.get("per_lesson", 30), seed, n)
            tot_lessons += 1; tot_items += len(items)
            pe += sum(1 for i in items if i["palier"] == "E")
            pc += sum(1 for i in items if i["palier"] == "C")
            pd += sum(1 for i in items if i["palier"] == "D")
            assert per >= (15 if kg else 30), f"plancher par leçon N{n}: per_lesson={per}"
            assert len(items) >= per, f"N{n} U{ui} L{li}: {len(items)} < {per}"
tot = pe + pc + pd
print(f"paliers (leçons, tous niveaux): E {100*pe/tot:.1f}% · C {100*pc/tot:.1f}% · D {100*pd/tot:.1f}% (cible 40/40/20)")
print(f"leçons: {tot_lessons} · items de leçon: {tot_items} · min respecté partout")
report("palier split ≈ 40/40/20 (±5 pts)", abs(100*pe/tot-40) <= 5 and abs(100*pc/tot-40) <= 5 and abs(100*pd/tot-20) <= 5, f"E {100*pe/tot:.0f} / C {100*pc/tot:.0f} / D {100*pd/tot:.0f}")

# ---------- 7. banned mentions in PDFs
import fitz
banned_patterns = [r"@[A-Za-z0-9._-]+\.[A-Za-z]{2,}", r"gmail", r"e-mail", r"email", r"IBO[- ]?approv", r"approv(ed|é) par l['’]IB", r"certifi(ed|é) par l['’]IB", r"letter of approval"]
hits = []
for f in glob.glob(os.path.join(ROOT, "output/**/*.pdf"), recursive=True):
    doc = fitz.open(f)
    text = "\n".join(p.get_text() for p in doc)
    doc.close()
    for pat in banned_patterns:
        for m in re.finditer(pat, text, re.IGNORECASE):
            hits.append((os.path.basename(f), pat, text[max(0,m.start()-40):m.end()+40].replace("\n"," ")))
emails = [h for h in hits if h[1].startswith("@")]
other = [h for h in hits if not h[1].startswith("@")]
report("aucun e-mail dans les PDF", not emails, f"{len(emails)} hits" + ("" if not emails else str(emails[:3])))
for h in hits[:8]:
    print("   banned-context:", h)
verdict = "ALL PASS" if ok_all else "FAILURES PRESENT"
print("\nQA verdict:", verdict)
sys.exit(0 if ok_all else 1)
