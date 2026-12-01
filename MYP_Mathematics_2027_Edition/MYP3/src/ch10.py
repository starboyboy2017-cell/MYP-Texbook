"""MYP Mathematics 3 — Chapter 10: Pythagoras' Theorem in 2D and 3D."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 10,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Right-Triangle Invariants Across Two & Three Dimensions",
    "title": "Pythagoras' Theorem in 2D and 3D",
    "kicker": "GEOMETRY  \u00b7  PYTHAGORAS a\u00b2+b\u00b2=c\u00b2, CONVERSE & 3D DIAGONALS",
    "key_concept": "Logic",
    "related_concepts": "Space, Generalization, Equivalence",
    "global_context": "Orientation in space and time",
    "exploration": "evolution, constraints and adaptation",
    "soi": "Logical area dissection generalizes Pythagoras' equivalence from flat triangles into three-dimensional space to overcome structural design constraints.",
    "factual": "How do Pythagoras' theorem, its converse, Pythagorean triples, and the 3D space-diagonal law `d^2 = l^2 + w^2 + h^2` solve length problems?",
    "conceptual": "How does applying two-dimensional right-triangle equivalence twice in perpendicular planes generalize distance seamlessly into 3D space?",
    "debatable": "Why did distinct ancient cultures independently discover Pythagorean triples centuries before formal deductive proof evolved?",
    "concept_link": "Deductive **logic** proves right-triangle area **equivalence** and extends that **generalization** into three-dimensional **space**.",
    "gc_link": "Connected to **Orientation in space and time** (*evolution, constraints and adaptation*), bracing diagonals and 3D clearances solve structural constraints from carpentry to robotics.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (spotting 2D right-triangle slices inside 3D solids) & Communication (exact surds)",
    "intro": (
        "Known to Babylonian clay-tablet scribes (`Plimpton 322`, c. 1800 BCE), ancient Indian *Sulba Sutra* "
        "altar builders, Chinese *Gougu* geometers, and proved deductively by Pythagoras and Euclid, **`a^2 + b^2 = c^2`** "
        "is the most celebrated theorem in mathematics (`370+` distinct proofs!). Chapter 10 proves both the theorem "
        "and its **converse**, masters `2D` composite polygons/chords, and extends into **3D space diagonals (`l^2 + w^2 + h^2`)** "
        "and **pyramid slant heights**."
    ),
    "objectives": [
        "Prove `a^2 + b^2 = c^2` visually (Bhaskara/Chou Pei dissection) and algebraically, and find missing hypotenuses or legs.",
        "Apply the **converse of Pythagoras' theorem** to test right (`=`), acute (`>`), and obtuse (`<`) triangles.",
        "Calculate altitudes and areas of isosceles/equilateral triangles, circle chords, and tangent segments.",
        "Solve **3D Pythagoras** problems: cuboid space diagonals `d = \u221a(l^2 + w^2 + h^2)` and cone/pyramid vertical vs slant heights.",
    ],
    "prior": "MYP 3 Chapters 3, 6 & 9 (Surds, 2D distance formula & similar triangles)",
    "warmup_diag": lambda c, x, y, w, h: D.right_triangle_trig(c, x, y, w, h, a="5 cm", b="12 cm", hyp="c = 13 cm", mode="pythag"),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Four Congruent Right Triangles Inside an `(a + b) \u00d7 (a + b)` Square!",
        "intro": "Arrange `4` identical right triangles (legs `a, b`, hypotenuse `c`) inside a big square of side `(a + b)` so their hypotenuses frame a tilted inner square of side `c`.",
        "steps": [
            "Why is each interior angle of the tilted inner quadrilateral `180\u00b0 - (\u03b1 + \u03b2) = 180\u00b0 - 90\u00b0 = 90\u00b0` (confirming it is a genuine square of area `c^2`)?",
            "Express the big square's area two ways: `(a + b)^2` vs `c^2 + 4 \u00d7 ((1/2)ab)`.",
            "Expand `a^2 + 2ab + b^2 = c^2 + 2ab` and subtract `2ab` from both sides!",
        ],
        "conjecture": "Cancelling `2ab` proves **`a^2 + b^2 = c^2`** for **every** right-angled triangle!",
    },
    "sections": [
        {
            "num": "10.1",
            "title": "Pythagoras' Theorem (`c^2 = a^2 + b^2` vs `a^2 = c^2 - b^2`) & Triples",
            "Badge": "CRITERION A, C  \u2666  SPACE  \u2666  PROOF",
            "paragraphs": [
                "The **hypotenuse `c`** is **always** the longest side, directly opposite the `90\u00b0` angle:\n"
                "\u2022 Finding the **hypotenuse**: **add** squares \u2192 `c = \u221a(a^2 + b^2)`.\n"
                "\u2022 Finding a **shorter leg**: **subtract** squares \u2192 `a = \u221a(c^2 - b^2)`.\n"
                "Recognising primitive **Pythagorean triples** (`(3,4,5), (5,12,13), (8,15,17), (7,24,25)`) and their multiples (`(6,8,10), (9,12,15)`) lets you spot answers in `1` second!",
            ],
            "key_terms": [
                ("Hypotenuse", "Longest side of a right-angled triangle, opposite the `90\u00b0` angle."),
                ("Pythagorean triple", "Three positive integers `(a, b, c)` satisfying `a^2 + b^2 = c^2`."),
            ],
        },
        {
            "num": "10.2",
            "title": "The Converse of Pythagoras: Acute, Right or Obtuse?",
            "Badge": "CRITERION A, C  \u2666  LOGIC  \u2666  CLASSIFICATION",
            "paragraphs": [
                "Sort a triangle's three sides so `a \u2264 b \u2264 c` (first checking `a + b > c` so a triangle exists!): if **`a^2 + b^2 = c^2`**, the angle opposite `c` is **exactly `90\u00b0`** (builders use a `3\u20134\u20135` knotted rope to square foundations!); if **`a^2 + b^2 > c^2`**, the triangle is **acute**; if **`a^2 + b^2 < c^2`**, the angle opposite `c` opened wider than `90\u00b0` (**obtuse**).",
            ],
        },
        {
            "num": "10.3",
            "title": "2D Applications: Isosceles Altitudes, Equilateral `(\u221a3/4)s^2` & Chords",
            "Badge": "CRITERION A, B  \u2666  GENERALIZATION  \u2666  SURDS",
            "paragraphs": [
                "Dropping a perpendicular from the apex of an **equilateral triangle** of side `s` bisects the base into `s/2`, giving exact altitude **`h = \u221a(s^2 - (s/2)^2) = (\u221a3 / 2)s`** and exact area **`A = (\u221a3 / 4)s^2`**!",
            ],
        },
        {
            "num": "10.4",
            "title": "Pythagoras in 3D: Cuboid Space Diagonals & Pyramid Heights",
            "Badge": "CRITERION A, D  \u2666  SPACE  \u2666  3D SLICES",
            "paragraphs": [
                "In a cuboid `l \u00d7 w \u00d7 h`, floor diagonal `AC` satisfies `AC^2 = l^2 + w^2`. Since vertical edge `CG = h` stands perpendicular to the **entire floor** (`\u2220ACG = 90\u00b0`!), applying Pythagoras a second time in `\u25b3ACG` gives **`AG^2 = AC^2 + h^2 = l^2 + w^2 + h^2 \u21d2 d = \u221a(l^2 + w^2 + h^2)`**! Do **NOT** round `AC` in the middle\u2014keep `AC^2` exact!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cuboid", dims=("12 cm", "4 cm", "3 cm")),
                "h": 66,
                "cap": "3D cuboid space diagonal d = \u221a(12\u00b2 + 4\u00b2 + 3\u00b2) = \u221a169 = 13 cm.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Finding a Shorter Leg in Exact Surd Form",
            "problem": "A `7 m` ladder leans against a vertical wall with its foot `2 m` from the wall. Find the exact height reached up the wall (`a\u221ab` form) and to `2` d.p.",
            "steps": [
                ("Subtract from hypotenuse `7^2`", "`h^2 = 7^2 - 2^2 = 49 - 4 = 45`"),
                ("Simplify `\u221a45`", "`h = \u221a(9 \u00d7 5) = 3\u221a5 \u2248 6.71 m`"),
            ],
            "answer": "`3\u221a5 m \u2248 6.71 m`",
            "check": "`(3\u221a5)^2 + 2^2 = 45 + 4 = 49 = 7^2` \u2713.",
        },
        {
            "title": "Algebraic Quadratic Pythagoras (`(x), (x+7), (x+8)`)",
            "problem": "A right-angled triangle has sides `x cm`, `(x + 7) cm`, and hypotenuse `(x + 8) cm`. Find `x` and its area.",
            "steps": [
                ("Expand `x^2 + (x + 7)^2 = (x + 8)^2`", "`x^2 + x^2 + 14x + 49 = x^2 + 16x + 64`"),
                ("Rearrange & factorise", "`x^2 - 2x - 15 = 0 \u21d2 (x - 5)(x + 3) = 0 \u21d2 x = 5` (reject `-3`)"),
                ("Sides `5, 12, 13` \u2192 Area", "`(1/2) \u00d7 5 \u00d7 12 = 30 cm^2`"),
            ],
            "answer": "`x = 5 cm`; Area `= 30 cm^2`",
            "check": "`5^2 + 12^2 = 169 = 13^2` \u2713.",
        },
        {
            "title": "Chord Distance From Circle Centre",
            "problem": "A chord `AB` of length `16 cm` lies inside a circle of radius `10 cm`. Find the perpendicular distance from centre `O` to chord `AB`.",
            "steps": [
                ("Perpendicular from `O` bisects `AB` (`AM = 8 cm`, Ch 8!)", "In right `\u25b3OMA`: `OA = 10`, `AM = 8`"),
                ("Solve `OM = \u221a(10^2 - 8^2)`", "`OM = \u221a36 = 6 cm`"),
            ],
            "answer": "`6 cm`",
            "check": "`6\u20138\u201310` right triangle \u2713.",
        },
        {
            "title": "3D Space Diagonal of a Pencil Box",
            "problem": "Can a `29 cm` knitting needle fit completely inside a closed rectangular box measuring `20 cm \u00d7 15 cm \u00d7 16 cm`?",
            "steps": [
                ("Compute 3D space diagonal `d`", "`d = \u221a(20^2 + 15^2 + 16^2) = \u221a(400 + 225 + 256) = \u221a881 \u2248 29.68 cm`"),
                ("Compare with `29 cm`", "Since `29.68 cm > 29 cm`, **yes** (thin needle fits from bottom-front-left to top-back-right)!"),
            ],
            "answer": "Yes (`d = \u221a881 \u2248 29.7 cm > 29 cm`)",
            "check": "Any single 2D face diagonal (`25 cm` max) would be too short\u20143D corner-to-corner unlocks the extra `4.7 cm`!",
        },
        {
            "title": "Square-Based Pyramid: Slant Edge vs Vertical Height!",
            "problem": "A square-based pyramid `VABCD` has square base side `10 m` and sloping corner edges `VA = VB = VC = VD = 13 m`. Find its **vertical height `VO`** (where `O` is the centre of `ABCD`).",
            "steps": [
                ("Base diagonal `AC` & half-diagonal `AO`!", "`AC = \u221a(10^2 + 10^2) = \u221a200 \u21d2 AO = \u221a200 / 2 = \u221a50` (`AO^2 = 50`!)"),
                ("Right `\u25b3VOA` (`VO^2 + AO^2 = VA^2`)", "`VO = \u221a(13^2 - 50) = \u221a119 \u2248 10.91 m`"),
            ],
            "answer": "`VO = \u221a119 \u2248 10.9 m`",
            "check": "Keeping `AO^2 = 50` exact avoided rounding `\u221a50 \u2248 7.07` early!",
        },
        {
            "title": "Shortest Spider Crawl on the Outside of a Cuboid (`Unfold the Net`!)",
            "problem": "A spider sits at corner `A(0,0,0)` of a `6 m \u00d7 5 m \u00d7 3 m` room and crawls along walls/floor to opposite ceiling corner `G(6,5,3)`. Find the shortest crawl distance!",
            "steps": [
                ("Unfold two adjacent faces flat (`3` candidate nets!)", "`\u221a((6+5)^2 + 3^2) = \u221a130`; `\u221a((6+3)^2 + 5^2) = \u221a106`; `\u221a((5+3)^2 + 6^2) = \u221a100 = 10 m`!"),
                ("Pick minimum (`pair` the two smaller edges `5+3`!)", "`10 m`"),
            ],
            "answer": "`10 m` (pairing `5 + 3 = 8` against `6`)",
            "check": "General theorem: pair the two smaller dimensions `(w + h)^2 + l^2` to minimise `(l+w+h)^2 - 2\u00b7\u2026`!",
        },
    ],
    "mispractices": [
        {"title": "Adding Squares When Hypotenuse Was ALREADY Given!", "work": "Hypotenuse `13`, leg `5 \u21d2 x = \u221a(13^2 + 5^2) = \u221a194 \u2248 13.9`!", "prompt": "Can a leg be *longer* than the hypotenuse `13`?!", "fix": "**Subtract**: `\u221a(13^2 - 5^2) = 12`!"},
        {"title": "Forgetting to Square-Root `c^2` at the End!", "work": "`c^2 = 3^2 + 4^2 = 25`, boxed `c = 25 cm`!", "prompt": "Can a triangle with sides `3` and `4` have third side `25`?!", "fix": "`c = \u221a25 = 5 cm`."},
        {"title": "Confusing Pyramid Slant Face Height (`VM`) With Slant Corner Edge (`VA`)!", "work": "Used `AO = 5` (`half-side`) with corner edge `VA = 13`!", "prompt": "`5 m` reaches midpoint `M` of an edge; `AO` goes to the **corner** `A`!", "fix": "`OM = 5 m` pairs with face-apothem `VM`, whereas `OA = 5\u221a2 m` pairs with corner-edge `VA`!"},
        {"title": "Testing Converse Against Non-Longest Side!", "work": "Sides `5, 13, 12`: checked `5^2 + 13^2 \u2260 12^2 \u21d2` not right-angled!", "prompt": "Which side MUST be candidate hypotenuse `c`?", "fix": "Always sort **`a \u2264 b \u2264 c` FIRST** (`c = 13`, the longest side)!"},
        {"title": "Using Full Isosceles Base `b` Instead of `b/2`!", "work": "Isosceles `10, 10, 12`: `h = \u221a(10^2 - 12^2)` (negative!).", "prompt": "Altitude bisects the base `12` into **`6` and `6`**!", "fix": "`h = \u221a(10^2 - 6^2) = 8`."},
        {"title": "Prematurely Rounding Floor Diagonal `AC` in 3D Pythagoras", "work": "`AC = \u221a50 \u2248 7.1 \u21d2 AC^2 = 50.41` (drift!).", "prompt": "You need `AC^2`, NOT `AC`!", "fix": "Keep **`AC^2 = l^2 + w^2 = 50` exact** (`d = \u221a(l^2+w^2+h^2)`)."},
        {"title": "Applying `a^2 + b^2 = c^2` to a Non-Right Triangle!", "work": "Triangle has `65\u00b0` angle, used `a^2 + b^2 = c^2`.", "prompt": "Pythagoras holds ONLY at `90\u00b0`!", "fix": "Non-right triangles require the **Cosine Rule** `c^2 = a^2 + b^2 - 2ab cos C` (MYP 4)!"},
        {"title": "Cancelling Squares `a^2 + b^2 = c^2 \u21d2 a + b = c`!", "work": "Square-rooted each term separately.", "prompt": "If `a + b = c`, the triangle flattens into a straight stick!", "fix": "`c = \u221a(a^2 + b^2) < a + b`."},
    ],
    "challenge_spotlight": {
        "title": "Two Poles & the Crossed-Wires Height Surprise!",
        "problem": "First warm-up classic: Two vertical poles of heights `9 m` and `15 m` stand `8 m` apart on flat ground. Find the straight-line length of a cable stretched taut from the **top of one pole to the top of the other**!",
        "hint": "Slide a horizontal line across from the `9 m` top to cut the `15 m` pole into `9 m + 6 m`!",
        "solution_outline": "Horizontal leg `= 8 m`, vertical height difference `= 15 - 9 = 6 m` \u2192 cable `= \u221a(8^2 + 6^2) = 10 m`!",
    },
    "applications_title": "Wheelchair Ramp Codes, 3D Drone Corridors, Roof Carpentry (`3-4-5`) & Pyramid Surveying",
    "idu": ("Design & Architecture", "Squaring timber frames with `3\u20134\u20135` diagonals and calculating hip-rafter corner lengths `\u221a(l^2+w^2+h^2)`."),
    "service": "Community Project: Auditing step rises and designing `1 : 12` wheelchair accessibility ramps for community buildings.",
    "rubrics": default_rubrics(9, "Accessibility Ramp & 3D Drone Corridor Design"),
    "summary": [
        "Right triangle (`\u2220C = 90\u00b0`): `c = \u221a(a^2 + b^2)` and `a = \u221a(c^2 - b^2)`.",
        "Converse (`a \u2264 b \u2264 c`): `a^2+b^2 = c^2` (right), `> c^2` (acute), `< c^2` (obtuse).",
        "Equilateral triangle of side `s`: `h = (\u221a3/2)s`, `A = (\u221a3/4)s^2`.",
        "3D cuboid space diagonal: `d = \u221a(l^2 + w^2 + h^2)`.",
    ],
    "glossary": [
        ("Pythagoras' theorem", "In any right-angled triangle, `a^2 + b^2 = c^2`."),
        ("Converse of Pythagoras", "If `a^2 + b^2 = c^2`, then the angle opposite `c` is `90\u00b0`."),
        ("Space diagonal", "3D segment joining opposite interior corners across the volume of a solid."),
        ("Slant height vs slant edge", "Perpendicular face apothem `VM` vs corner ridge `VA` of a pyramid."),
    ],
    "reflections": [
        "Why did Henry Perigal and Bhaskara's dissection proofs convince you visually in seconds?",
        "How does `d = \u221a(l^2 + w^2 + h^2)` generalise seamlessly to `n` dimensions in data science?!",
        "Pythagoras links **three sides** of a right triangle—what if you know **one side and one acute angle `\u03b8`**? Welcome to **Trigonometry** in Chapter 11!",
        "Notice how Chapter 9 similarity (`AA`) is the exact reason `sin \u03b8, cos \u03b8, tan \u03b8` depend only on `\u03b8`!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
