"""Build & QA Entry Point for MYP Mathematics 2 (2027 Flagship Edition) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Integers, Divisibility, Prime Factorisation (HCF & LCM) and Rational Numbers", "Number"),
    ("ch02", "Ratios, Proportions and Scale Drawings", "Number"),
    ("ch03", "Rates, Travel Graphs, Currency Exchange and Direct/Inverse Proportion", "Number"),
    ("ch04", "Rational Numbers, Integer Indices, Significant Figures and Percentage Change", "Number"),
    ("ch05", "Algebraic Manipulation, Index Laws and Factorising Linear Expressions", "Algebra"),
    ("ch06", "Multi-Step Linear Equations, Flowcharts, Formulae and Inequalities", "Algebra"),
    ("ch07", "Linear Sequences (nth Term), Mappings and Straight-Line Graphs (y = mx + c)", "Algebra"),
    ("ch08", "Geometric Reasoning: Parallel Lines, Triangle Proofs, Constructions and Bearings", "Geometry and Trigonometry"),
    ("ch09", "Circles, Trapezia, Kites and Composite 2D Mensuration", "Geometry and Trigonometry"),
    ("ch10", "3D Solids, Plans & Elevations, Surface Area and Volume of Prisms & Cylinders", "Geometry and Trigonometry"),
    ("ch11", "Geometric Transformations: Translations, Reflections, Rotations and Enlargements", "Geometry and Trigonometry"),
    ("ch12", "Sampling, Categorical Graphs, Grouped Data, Stem-and-Leaf and Box Plots", "Statistics and Probability"),
    ("ch13", "Venn Diagrams, Two-Way Tables, Sample-Space Grids, Tree Diagrams and Experimental Probability", "Statistics and Probability"),
]


def main():
    final_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final"))
    os.makedirs(final_dir, exist_ok=True)
    out_pdf = os.path.join(final_dir, "MYP_Mathematics_2_2027_Edition.pdf")
    out_docx = os.path.join(final_dir, "MYP_Mathematics_2_2027_Edition.docx")

    res = runner.build_volume(
        level=2,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        out_pdf=out_pdf,
        out_docx=out_docx,
        use_units=True,
    )
    rep = qa_check.audit_book(
        level=2,
        min_pages=450,
        pdf_path=out_pdf,
        docx_path=out_docx,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        spot_png_dir="/tmp/spot_myp2",
    )
    rep["pdf_mb"] = res["pdf_mb"]
    rep["docx_mb"] = res["docx_mb"]
    with open(os.path.join(final_dir, "QA_REPORT_MYP2.json"), "w") as f:
        json.dump(rep, f, indent=2)

    print("\n=== MYP MATHEMATICS 2 QA SUMMARY ===")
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
