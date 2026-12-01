"""Build & QA Entry Point for MYP Mathematics 5 (2027 Flagship Edition · 17 Chapters · Standard & [EXTENDED]) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Number Systems, Exponents, Surds, Bounds, Sets and Venn Diagrams", "Number"),
    ("ch02", "Direct & Inverse Variation, Power Models and Dimensional Analysis", "Number"),
    ("ch03", "Exponential Functions, Growth Models and Logarithms [EXTENDED]", "Number"),
    ("ch04", "Algebraic Fractions, Quadratic Equations, Parabola Models and Non-Linear Systems", "Algebra"),
    ("ch05", "Polynomials, Remainder & Factor Theorems and Rational Functions [EXTENDED]", "Algebra"),
    ("ch06", "Relations, Functions, Domain & Range, Transformations, Composites and Inverses", "Algebra"),
    ("ch07", "Number Sequences: Arithmetic, Quadratic, Geometric and Financial Recurrences", "Algebra"),
    ("ch08", "Arithmetic & Geometric Series, Sigma Notation [EXTENDED] and Annuities", "Algebra"),
    ("ch09", "Linear Inequalities, Linear Programming [EXTENDED] and Non-Linear Inequalities", "Algebra"),
    ("ch10", "Coordinate Geometry, Similarity Scale Factors, 3D Mensuration and 3D Trigonometry", "Geometry and Trigonometry"),
    ("ch11", "Circle Theorems: Formal Proofs and Intersecting Chords [EXTENDED]", "Geometry and Trigonometry"),
    ("ch12", "Sine & Cosine Rules, Bearings, Unit Circle, Radians and Trigonometric Identities [EXTENDED]", "Geometry and Trigonometry"),
    ("ch13", "Vectors in 2D & 3D and Transformation Matrices [EXTENDED]", "Geometry and Trigonometry"),
    ("ch14", "Univariate Continuous Data, Box Plots, Cumulative Frequency, Standard Deviation and Regression", "Statistics and Probability"),
    ("ch15", "Compound Probability, Venn & Tree Diagrams, Conditional Events and Combinatorics", "Statistics and Probability"),
    ("ch16", "Rates of Change, Gradients of Curves and Introductory Calculus [EXTENDED]", "Algebra"),
    ("ch17", "The MYP Personal Project & On-Screen eAssessment Mastery", "Statistics and Probability"),
]


def main():
    final_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final"))
    os.makedirs(final_dir, exist_ok=True)
    out_pdf = os.path.join(final_dir, "MYP_Mathematics_5_2027_Edition.pdf")
    out_docx = os.path.join(final_dir, "MYP_Mathematics_5_2027_Edition.docx")

    res = runner.build_volume(
        level=5,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        out_pdf=out_pdf,
        out_docx=out_docx,
        use_units=True,
    )
    rep = qa_check.audit_book(
        level=5,
        min_pages=480,
        pdf_path=out_pdf,
        docx_path=out_docx,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        spot_png_dir="/tmp/spot_myp5",
    )
    rep["pdf_mb"] = res["pdf_mb"]
    rep["docx_mb"] = res["docx_mb"]
    with open(os.path.join(final_dir, "QA_REPORT_MYP5.json"), "w") as f:
        json.dump(rep, f, indent=2)

    print("\n=== MYP MATHEMATICS 5 QA SUMMARY ===")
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
