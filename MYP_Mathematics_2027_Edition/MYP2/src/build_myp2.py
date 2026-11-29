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
    ("ch01", "Ratios, Proportions and Scale Drawings", "Number"),
    ("ch02", "Rates, Compound Measures and Direct/Inverse Proportion", "Number"),
    ("ch03", "Rational Numbers, Integer Indices, Significant Figures and Percentage Change", "Number"),
    ("ch04", "Algebraic Manipulation, Index Laws and Factorising Linear Expressions", "Algebra"),
    ("ch05", "Multi-Step Linear Equations, Formulae and Inequalities", "Algebra"),
    ("ch06", "Linear Sequences, Mappings and Straight-Line Graphs (y = mx + c)", "Algebra"),
    ("ch07", "Geometric Reasoning: Parallel Lines, Polygon Angles and Bearings", "Geometry and Trigonometry"),
    ("ch08", "Circles, Trapezia, Kites and Composite 2D Mensuration", "Geometry and Trigonometry"),
    ("ch09", "3D Solids, Plans & Elevations, Surface Area and Volume of Prisms & Cylinders", "Geometry and Trigonometry"),
    ("ch10", "Geometric Transformations: Translations, Reflections, Rotations and Enlargements", "Geometry and Trigonometry"),
    ("ch11", "Univariate Statistics: Grouped Data, Stem-and-Leaf, Quartiles and Box Plots", "Statistics and Probability"),
    ("ch12", "Sample-Space Grids, Tree Diagrams and Probability Simulations", "Statistics and Probability"),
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
    )
    rep = qa_check.audit_book(
        level=2,
        min_pages=400,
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
