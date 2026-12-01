"""Build & QA Entry Point for MYP Mathematics 4 (2027 Flagship Edition · 16 Chapters · Standard & [EXTENDED]) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Number Systems, Sets, Interval Notation and Venn Diagrams", "Number"),
    ("ch02", "Indices, Standard Form, Surds, Bounds and Algebraic Number Proof", "Number"),
    ("ch03", "Direct & Inverse Proportion, Financial Mathematics and Exponential Growth", "Number"),
    ("ch04", "Algebraic Fractions, Rational Expressions and Complex Formulae", "Algebra"),
    ("ch05", "Coordinate Geometry, Linear Functions, Simultaneous Equations and Inequalities", "Algebra"),
    ("ch06", "Quadratic Equations: Factorising, Completing the Square & Quadratic Formula", "Algebra"),
    ("ch07", "Functions, Domain, Range and Piecewise/Modulus Models", "Algebra"),
    ("ch08", "Quadratic, Cubic, Reciprocal and Exponential Functions & Graphs", "Algebra"),
    ("ch09", "Arithmetic, Quadratic and Geometric Sequences", "Algebra"),
    ("ch10", "Deductive Geometry, Similarity Scale Factors and Circle Theorems", "Geometry and Trigonometry"),
    ("ch11", "Right & Non-Right Trigonometry, Bearings and 3D Problems", "Geometry and Trigonometry"),
    ("ch12", "Circular Arcs, Sectors, Segments and Frustums / Composite 3D Solids", "Geometry and Trigonometry"),
    ("ch13", "Sampling, Box Plots, Cumulative Frequency, Histograms and Bivariate Scatter", "Statistics and Probability"),
    ("ch14", "Probability: Sample Spaces, Venn & Tree Diagrams, Conditional Events and Expectation", "Statistics and Probability"),
    ("ch15", "Algorithms, Flowcharts, Networks and Graph Theory [EXTENDED]", "Algebra"),
    ("ch16", "The MYP Community Project: Sampling, Optimization and Sustainable Action", "Statistics and Probability"),
    ("ch17", "The Unit Circle, Sine and Cosine Functions and Periodic Motion", "Geometry and Trigonometry"),
]


def main():
    final_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final"))
    os.makedirs(final_dir, exist_ok=True)
    out_pdf = os.path.join(final_dir, "MYP_Mathematics_4_2027_Edition.pdf")
    out_docx = os.path.join(final_dir, "MYP_Mathematics_4_2027_Edition.docx")

    res = runner.build_volume(
        level=4,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        out_pdf=out_pdf,
        out_docx=out_docx,
        use_units=True,
    )
    rep = qa_check.audit_book(
        level=4,
        min_pages=460,
        pdf_path=out_pdf,
        docx_path=out_docx,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        spot_png_dir="/tmp/spot_myp4",
    )
    rep["pdf_mb"] = res["pdf_mb"]
    rep["docx_mb"] = res["docx_mb"]
    with open(os.path.join(final_dir, "QA_REPORT_MYP4.json"), "w") as f:
        json.dump(rep, f, indent=2)

    print("\n=== MYP MATHEMATICS 4 QA SUMMARY ===")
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
