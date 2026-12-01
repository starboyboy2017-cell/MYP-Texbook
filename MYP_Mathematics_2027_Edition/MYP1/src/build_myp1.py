"""Build & QA Entry Point for MYP Mathematics 1 (2027 Flagship Edition) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Number Systems, Place Value, Scales and Time", "Number"),
    ("ch02", "Directed Numbers and the Four Operations", "Number"),
    ("ch03", "Powers, Roots and Order of Operations", "Number"),
    ("ch04", "Factors, Multiples and Prime Factorisation", "Number"),
    ("ch05", "Fractions, Decimals and Rational Operations", "Number"),
    ("ch06", "Percentages and Introductory Ratios", "Number"),
    ("ch07", "Patterns, Flowcharts, Sequences and Generalisation", "Algebra"),
    ("ch08", "Algebraic Expressions, Equations and Formulae", "Algebra"),
    ("ch09", "Angles, Polygons and Geometric Constructions", "Geometry and Trigonometry"),
    ("ch10", "Perimeter, Area, 3D Solids, Nets, Surface Area and Volume", "Geometry and Trigonometry"),
    ("ch11", "Coordinates, Compass Location, Scale Diagrams and Transformations", "Geometry and Trigonometry"),
    ("ch12", "Sets, Logical Classification and Two-Set Venn Diagrams", "Statistics and Probability"),
    ("ch13", "Data Management, Averages, Pictograms and Line Graphs", "Statistics and Probability"),
    ("ch14", "Chance, Sample Spaces and Introductory Probability", "Statistics and Probability"),
]


def main():
    final_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final"))
    os.makedirs(final_dir, exist_ok=True)
    out_pdf = os.path.join(final_dir, "MYP_Mathematics_1_2027_Edition.pdf")
    out_docx = os.path.join(final_dir, "MYP_Mathematics_1_2027_Edition.docx")

    res = runner.build_volume(
        level=1,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        out_pdf=out_pdf,
        out_docx=out_docx,
        use_units=True,
    )
    rep = qa_check.audit_book(
        level=1,
        min_pages=460,
        pdf_path=out_pdf,
        docx_path=out_docx,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        spot_png_dir="/tmp/spot_myp1",
    )
    rep["pdf_mb"] = res["pdf_mb"]
    rep["docx_mb"] = res["docx_mb"]
    with open(os.path.join(final_dir, "QA_REPORT_MYP1.json"), "w") as f:
        json.dump(rep, f, indent=2)

    print("\n=== MYP MATHEMATICS 1 QA SUMMARY ===")
    print(f"Pages: {rep['pages']} (min {rep['min_pages']}) | Chapters: {rep['chapters']}")
    print(f"Total Questions: {rep['total_questions']} | Visual Questions: {rep['visual_questions']} ({rep['visual_pct']}%)")
    print(f"PDF: {res['pdf_mb']} MB | DOCX: {res['docx_mb']} MB ({rep['docx_paragraphs']} paras, {rep['docx_tables']} tables)")
    print(f"QA Passed: {rep['passed']} | Errors: {len(rep['errors'])}")
    for e in rep["errors"]:
        print("  ERROR:", e)
    if not rep["passed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
