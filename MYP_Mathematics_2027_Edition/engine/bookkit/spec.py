"""Design specification for MYP Mathematics 1-5 — 2027 Edition by Sadikou Moukoddim."""
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4

BOOK_LEVEL    = 1
BOOK_TITLE    = "MYP Mathematics 1"
BOOK_AUTHOR   = "Sadikou Moukoddim"
BOOK_EDITION  = "2027 Edition"
BOOK_SUBTITLE = "A Concept-Based Inquiry Coursebook for IB MYP Year 1"
BOOK_PATHWAY  = "Foundation Pathway"

LEVEL_META = {
    1: ("MYP Mathematics 1", "A Concept-Based Inquiry Coursebook for IB MYP Year 1",
        "MYP LEVEL 1  \u00b7  YEAR 1 MATHEMATICS",
        "MYP Mathematics 1 opens the coherent five-year series (MYP 1 to MYP 5) written for international classrooms and independent learners alike. Every chapter guides students from hands-on discovery to crystal-clear explanations, visual demonstrations of why rules hold, 6+ worked examples with 'Try it yourself' drills, 80+ graded Core, Developing, Challenge and Mixed practice questions, diagnostic 'Spot the mistake' tasks, dedicated Criteria A\u2013D sets, eAssessment questions, a 20-mark Unit Test, and Spiral Review."),
    2: ("MYP Mathematics 2", "A Concept-Based Inquiry Coursebook for IB MYP Year 2",
        "MYP LEVEL 2  \u00b7  YEAR 2 MATHEMATICS",
        "MYP Mathematics 2 builds directly on Year 1 across Ratios & Scale, Rates & Direct/Inverse Proportion, Rational Indices & Percentage Change, Linear Factorisation, Multi-Step Equations & Inequalities, Straight-Line Graphs y = mx + c, Polygon & Bearing Proofs, Circles & 3D Cylinders, Transformations, Quartiles & Box Plots, and Two-Stage Tree Diagrams."),
    3: ("MYP Mathematics 3", "A Concept-Based Inquiry Coursebook for IB MYP Year 3",
        "MYP LEVEL 3  \u00b7  YEAR 3 MATHEMATICS  \u00b7  INCLUDES COMMUNITY PROJECT",
        "MYP Mathematics 3 bridges middle-years intuition to deductive proof and algebraic modelling across Irrationals & Surds, Scientific Notation & Finance, Binomial & Quadratic Factorisation, Coordinate Geometry, Simultaneous Equations, Quadratic Sequences, Congruence & Similarity, Pythagoras & Trigonometry, Cones & Spheres, Bivariate Data, 3-Set Venn & Tree Probability, and the MYP Community Project."),
    4: ("MYP Mathematics 4", "Standard & Extended Coursebook for IB MYP Year 4",
        "MYP LEVEL 4  \u00b7  STANDARD & [EXTENDED]  \u00b7  INCLUDES COMMUNITY PROJECT",
        "MYP Mathematics 4 launches the Standard and [EXTENDED] pathways across Rational Indices & Bounds, Compound Finance, Algebraic Fractions, Completing the Square & Quadratic Formula, Functions & Domains, Non-Linear Graphs, Geometric Sequences, Scale Factors k\u00b2/k\u00b3, 3D Trigonometry, Sectors & Frustums, Histograms & Cumulative Frequency, Conditional Trees, Networks [EXTENDED], and the Community Project."),
    5: ("MYP Mathematics 5", "Standard & Extended Coursebook for IB MYP Year 5",
        "MYP LEVEL 5  \u00b7  STANDARD & [EXTENDED]  \u00b7  PERSONAL PROJECT & eASSESSMENT",
        "MYP Mathematics 5 culminates the five-year series for IB Diploma AA/AI readiness across Direct/Inverse Variation, Logarithms & Exponentials, Polynomials & Rational Functions [EXTENDED], Composite & Inverse Functions, Arithmetic/Geometric Series, Linear Programming, Circle Theorems, Sine & Cosine Rules, Vectors & Matrices [EXTENDED], Standard Deviation & Regression, Conditional Probability & Combinatorics, Pre-Calculus [EXTENDED], and the Personal Project & eAssessment."),
}


def configure_book(level: int):
    global BOOK_LEVEL, BOOK_TITLE, BOOK_SUBTITLE, BOOK_PATHWAY
    BOOK_LEVEL = int(level)
    t, sub, pw, _ = LEVEL_META[BOOK_LEVEL]
    BOOK_TITLE = t
    BOOK_SUBTITLE = sub
    BOOK_PATHWAY = pw


PAGE_W, PAGE_H = A4                      # 595.276 x 841.890 pt (210 x 297 mm)

MARGIN_OUTER  = 54.0
MARGIN_INNER  = 48.0
MARGIN_TOP    = 64.0
MARGIN_BOTTOM = 60.0

HEAD_RULE_Y = PAGE_H - 43.0
HEAD_TEXT_Y = PAGE_H - 38.0
FOLIO_Y     = 36.0

GUTTER   = 16.0
TEXT_W   = PAGE_W - MARGIN_OUTER - MARGIN_INNER     # 493.28 pt
MAIN_W   = 330.0
MARGIN_W = TEXT_W - MAIN_W - GUTTER
COL_W    = MAIN_W
TEXT_H   = PAGE_H - MARGIN_TOP - MARGIN_BOTTOM      # 717.89 pt
BASELINE = 13.5

PAPER      = HexColor("#FFFFFF")
CREAM      = HexColor("#FAF7F0")
CREAM_SOFT = HexColor("#FDFBF6")
INK        = HexColor("#1A2321")
INK_SOFT   = HexColor("#3A4744")
INK_MUTE   = HexColor("#63706D")
RULE       = HexColor("#D8D1C3")
RULE_SOFT  = HexColor("#E7E1D4")

GOLD       = HexColor("#B5893A")
GOLD_DEEP  = HexColor("#8A6421")
GOLD_PALE  = HexColor("#DFD5C2")
SAND       = HexColor("#F7EFE0")
SAND_EDGE  = HexColor("#DECFA9")
BLUSH      = HexColor("#F9EBE7")
BLUSH_EDGE = HexColor("#E2B8AE")
MIST       = HexColor("#ECF2EE")
MIST_EDGE  = HexColor("#C5D6CC")
SLATE      = HexColor("#34526E")
SLATE_PALE = HexColor("#EBF0F6")
TERRACOTTA = HexColor("#AD4328")
SAGE       = HexColor("#2E6352")
GREEN      = HexColor("#143D33")
GREEN_DEEP = HexColor("#0C2620")
GREEN_MID  = HexColor("#1F5C4D")

BRANCHES = {
    "Number": {
        "name": "Number",
        "ib_branch": "Numerical and abstract reasoning",
        "code": "NUM",
        "icon": "branch_number",
        "dark": HexColor("#143D33"),
        "mid": HexColor("#1F5C4D"),
        "accent": HexColor("#2B7A65"),
        "tint": HexColor("#EBF3F0"),
        "edge": HexColor("#B7D4CA"),
        "hex_dark": "143D33",
        "hex_tint": "EBF3F0",
    },
    "Algebra": {
        "name": "Algebra",
        "ib_branch": "Thinking with models & abstract reasoning",
        "code": "ALG",
        "icon": "branch_algebra",
        "dark": HexColor("#1B3358"),
        "mid": HexColor("#294D82"),
        "accent": HexColor("#3B6BB0"),
        "tint": HexColor("#ECF1F8"),
        "edge": HexColor("#BCCCE6"),
        "hex_dark": "1B3358",
        "hex_tint": "ECF1F8",
    },
    "Geometry and Trigonometry": {
        "name": "Geometry and Trigonometry",
        "ib_branch": "Spatial reasoning",
        "code": "GEO",
        "icon": "branch_geometry",
        "dark": HexColor("#5C3A12"),
        "mid": HexColor("#85541B"),
        "accent": HexColor("#B07126"),
        "tint": HexColor("#F9F2E7"),
        "edge": HexColor("#E0C9A6"),
        "hex_dark": "5C3A12",
        "hex_tint": "F9F2E7",
    },
    "Statistics and Probability": {
        "name": "Statistics and Probability",
        "ib_branch": "Reasoning with data",
        "code": "STP",
        "icon": "branch_stats",
        "dark": HexColor("#61211E"),
        "mid": HexColor("#8F322E"),
        "accent": HexColor("#B8443F"),
        "tint": HexColor("#F9EDEC"),
        "edge": HexColor("#E2BDBC"),
        "hex_dark": "61211E",
        "hex_tint": "F9EDEC",
    },
}

F_DISPLAY = "Playfair"
F_TEXT    = "SourceSerif"
F_SANS    = "Inter"
F_SYM     = "Sym"

SZ_COVER_TITLE = 58
SZ_PART_TITLE  = 38
SZ_CH_TITLE    = 30
SZ_FM_TITLE    = 25
SZ_H2          = 17.5
SZ_H3          = 11.2
SZ_H4          = 9.3
SZ_LEAD        = 11.4
SZ_BODY        = 9.75
SZ_SMALL       = 8.4
SZ_ITEM        = 9.35
SZ_CAPTION     = 7.3
SZ_LABEL       = 6.5
SZ_TABLE       = 8.3

LD_BODY  = 14.8
LD_LEAD  = 16.8
LD_ITEM  = 13.8
LD_SMALL = 12.2
LD_CAP   = 9.9
LD_TABLE = 11.4

TRACK_LABEL = 1.65

PANEL_PAD_X = 11.0
PANEL_PAD_Y = 9.0
PANEL_RULE  = 2.8
PANEL_GAP   = 8.5

TIERS = {
    "Try":        ("TRY IT YOURSELF", HexColor("#1F5C4D"), HexColor("#EBF3F0"), "Immediate check on the worked example above"),
    "Core":       ("CORE",            HexColor("#2B7A65"), HexColor("#EBF3F0"), "Foundational fluency & direct representation"),
    "Developing": ("DEVELOPING",      HexColor("#294D82"), HexColor("#ECF1F8"), "Multi-step reasoning & connecting ideas"),
    "Challenge":  ("CHALLENGE",       HexColor("#AD4328"), HexColor("#F9EBE7"), "Unfamiliar problem solving & generalisation"),
    "Mixed":      ("MIXED PRACTICE",  HexColor("#5C3A12"), HexColor("#F9F2E7"), "Unlabelled synthesis across all sections of the chapter"),
    "CritA":      ("CRITERION A SET", HexColor("#2B7A65"), HexColor("#EBF3F0"), "Knowing and understanding (familiar & unfamiliar)"),
    "CritB":      ("CRITERION B SET", HexColor("#294D82"), HexColor("#ECF1F8"), "Investigating patterns, generalising & justifying"),
    "CritC":      ("CRITERION C SET", HexColor("#8A6421"), HexColor("#F7EFE0"), "Communicating notation, representations & reasoning"),
    "CritD":      ("CRITERION D SET", HexColor("#AD4328"), HexColor("#F9EBE7"), "Applying mathematics in authentic real-life contexts"),
    "Exam":       ("eASSESSMENT",     HexColor("#1B3358"), HexColor("#ECF1F8"), "IB MYP on-screen examination style questions"),
    "Test":       ("UNIT TEST",       HexColor("#61211E"), HexColor("#F9EDEC"), "Timed summative chapter test (~20 marks)"),
    "Spiral":     ("SPIRAL REVIEW",   HexColor("#34526E"), HexColor("#EBF0F6"), "Cumulative retention across earlier chapters & books"),
    "Review":     ("CUMULATIVE REVIEW", HexColor("#143D33"), HexColor("#EBF3F0"), "Cross-chapter mastery & synthesis"),
    "Mock":       ("MOCK EXAMINATION",  HexColor("#61211E"), HexColor("#F9EDEC"), "Full-length MYP examination paper"),
}

CRITERIA = {
    "A": ("Knowing and understanding", HexColor("#2B7A65")),
    "B": ("Investigating patterns",    HexColor("#294D82")),
    "C": ("Communicating",             HexColor("#8A6421")),
    "D": ("Applying mathematics in real-life contexts", HexColor("#AD4328")),
}
