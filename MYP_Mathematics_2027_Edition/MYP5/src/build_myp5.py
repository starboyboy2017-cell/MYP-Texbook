"""Build & QA Entry Point for MYP Mathematics 5 (2027 Flagship Edition · Standard & [EXTENDED]) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Direct and Inverse Variation, Power Models and Dimensional Analysis", "Number"),
    ("ch02", "Exponentials, Logarithms and Continuous Models", "Number"),
    ("ch03", "Polynomials, Remainder & Factor Theorems and Rational Functions [EXTENDED]", "Algebra"),
    ("ch04", "Function Transformations, Composites f(g(x)) and Inverses f^{-1}(x)", "Algebra"),
    ("ch05", "Arithmetic and Geometric Series, Sigma Notation and Annuities", "Algebra"),
    ("ch06", "Systems of Inequalities and Linear / Non-Linear Optimization", "Algebra"),
    ("ch07", "Circle Theorems and Formal Deductive Geometric Proof", "Geometry and Trigonometry"),
    ("ch08", "Non-Right Trigonometry (Sine & Cosine Rules) and Periodic Functions", "Geometry and Trigonometry"),
    ("ch09", "Vectors in 2D/3D and 2x2 Transformation Matrices", "Geometry and Trigonometry"),
    ("ch10", "Standard Deviation, Correlation, Linear Regression and Data Validity", "Statistics and Probability"),
    ("ch11", "Conditional Probability, Bayes Trees, Permutations and Combinations", "Statistics and Probability"),
    ("ch12", "Rates of Change, Gradients of Curves and Pre-Calculus Foundations [EXTENDED]", "Algebra"),
    ("ch13", "The MYP Personal Project & On-Screen eAssessment Mastery", "Statistics and Probability"),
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
    )
    rep = qa_check.audit_book(
        level=5,
        min_pages=400,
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
