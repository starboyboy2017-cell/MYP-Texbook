"""Build & QA Entry Point for MYP Mathematics 3 (2027 Flagship Edition · 15 Chapters incl. Community Project) by Sadikou Moukoddim."""
import os
import sys
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.dirname(__file__))

import runner
import qa_check

CHAPTERS = [
    ("ch01", "Sets, Real Numbers and Venn Diagrams", "Number"),
    ("ch02", "Integer & Fractional Indices and Standard Form (A \u00d7 10^n)", "Number"),
    ("ch03", "Irrational Numbers, Surds and Measurement Bounds", "Number"),
    ("ch04", "Ratios, Rates, Proportion, Time Zones and Financial Mathematics", "Number"),
    ("ch05", "Linear Equations, Formulae, Algebraic Fractions, Binomials and Factorising", "Algebra"),
    ("ch06", "Coordinate Geometry: Distance, Midpoint, Perpendicular Lines and Locus", "Algebra"),
    ("ch07", "Simultaneous Linear Equations and Linear Regions", "Algebra"),
    ("ch08", "Quadratic Equations, Non-Linear Sequences and Parabolas", "Algebra"),
    ("ch09", "Congruence, Similarity, Deductive Proofs and Tessellations", "Geometry and Trigonometry"),
    ("ch10", "Pythagoras' Theorem in 2D and 3D", "Geometry and Trigonometry"),
    ("ch11", "Right-Angled Trigonometry (sin, cos, tan) and Angles of Elevation/Depression", "Geometry and Trigonometry"),
    ("ch12", "Circles, Arcs, Sectors and 3D Mensuration: Prisms, Cylinders, Cones, Pyramids and Spheres", "Geometry and Trigonometry"),
    ("ch13", "Sampling, Grouped Data, Cumulative Frequency, Histograms and Bivariate Scatter", "Statistics and Probability"),
    ("ch14", "Sample Spaces, Two-Way Tables, Conditional Probability, Tree Diagrams and Venn Diagrams", "Statistics and Probability"),
    ("ch15", "The MYP Community Project: Needs-Assessment Surveys, Budgeting and Impact Evaluation", "Statistics and Probability"),
    ("ch16", "Transformations, Symmetry and Cultural Pattern", "Geometry and Trigonometry"),
]


def main():
    final_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final"))
    os.makedirs(final_dir, exist_ok=True)
    out_pdf = os.path.join(final_dir, "MYP_Mathematics_3_2027_Edition.pdf")
    out_docx = os.path.join(final_dir, "MYP_Mathematics_3_2027_Edition.docx")

    res = runner.build_volume(
        level=3,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        out_pdf=out_pdf,
        out_docx=out_docx,
        use_units=True,
    )
    rep = qa_check.audit_book(
        level=3,
        min_pages=460,
        pdf_path=out_pdf,
        docx_path=out_docx,
        chapter_modules=CHAPTERS,
        extras_module_name="book_extras",
        spot_png_dir="/tmp/spot_myp3",
    )
    rep["pdf_mb"] = res["pdf_mb"]
    rep["docx_mb"] = res["docx_mb"]
    with open(os.path.join(final_dir, "QA_REPORT_MYP3.json"), "w") as f:
        json.dump(rep, f, indent=2)

    print("\n=== MYP MATHEMATICS 3 QA SUMMARY ===")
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
