"""MYP Mathematics 5 — Chapter 13: Vectors in 2D/3D and 2x2 Transformation Matrices."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 13,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Vector Algebra, Scalar Product & Linear Matrix Transformations",
    "title": "Vectors in 2D/3D and 2x2 Transformation Matrices",
    "kicker": "GEOMETRY & TRIGONOMETRY  \u00b7  STANDARD & [EXTENDED]  \u00b7  VECTORS & MATRICES",
    "key_concept": "Form",
    "related_concepts": "Space, Representation, Systems",
    "global_context": "Scientific and technical innovation",
    "exploration": "digital life, virtual environments and the Information Age",
    "soi": "Vector and matrix forms provide compact algebraic representations that drive spatial motion, lighting, and linear transformation systems in virtual environments.",
    "factual": "How do 2D/3D vectors, collinearity ratios, the scalar product `a · b = |a||b| cos θ`, and `2 × 2` transformation matrices, determinants, and inverses operate?",
    "conceptual": "Why do the images of just two basis vectors `(1, 0)` and `(0, 1)` completely determine every linear matrix transformation and its area scale `|det M|`?",
    "debatable": "As real-time 3D matrix engines construct lifelike virtual environments, how blurred will the boundary between simulated and physical space become?",
    "concept_link": "Column vectors and `2 × 2` matrix **forms** give 3D **space** and coupled linear **systems** a unified, GPU-ready algebraic **representation**.",
    "gc_link": "Within **Scientific and technical innovation** (*digital life, virtual environments and the Information Age*), dot-product shading and matrix pipelines render every 3D scene.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (proving collinearity via `PQ = k QR` & tracking non-commutative matrix order `BA` vs `AB`)",
    "intro": (
        "How does a flight computer combine aircraft airspeed with a crosswind, or a `3D` graphics engine rotate `100,000` "
        "mesh vertices `60` times per second? Chapter 13 builds **2D position & displacement vector geometry**, "
        "vector proofs of **parallelism & collinearity**, **`[EXTENDED]` 3D vectors & the scalar (`dot`) product "
        "`u \u00b7 v = |u||v| cos \u03b8`**, and **`[EXTENDED]` `2 \u00d7 2` matrix algebra, determinants (`signed area scale factor!`), "
        "inverses `M^{-1}`, and linear plane transformations**."
    ),
    "objectives": [
        "Add, subtract, and scale vectors in component and `i, j` notation; find magnitude `|v| = \u221a(x^2 + y^2)`, unit vectors `v / |v|`, and `AB = OB - OA`.",
        "Construct deductive vector proofs of midpoints, internal ratio division, parallelism (`u = \u03bbv`), and collinearity (`AB = \u03bb BC` sharing `B`).",
        "**`[EXTENDED]`** Compute 3D magnitudes, distances, and the **scalar product `u \u00b7 v = u_1 v_1 + u_2 v_2 + u_3 v_3 = |u||v|cos \u03b8`** (`u \u22a5 v \u21d4 u \u00b7 v = 0`).",
        "**`[EXTENDED]`** Multiply `2 \u00d7 2` matrices, evaluate `det(M) = ad - bc` (`area scale factor |det M|`) & `M^{-1}`, and map polygons under matrix transformations.",
    ],
    "prior": "MYP 3–4 Transformations (Reflections, rotations & negative enlargements) & Chapter 12 Cosine Rule",
    "warmup_diag": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, polygon_pts=[(0, 0), (3, 1), (1, 3)], poly2_pts=[(0, 0), (-1, 3), (-3, 1)]),
    "warmup_diag_h": 58,
    "explore": {
        "title": "Where Do `2 \u00d7 2` Transformation Matrices Come From? Watch Only `(1, 0)` and `(0, 1)`!",
        "intro": "Apply ANY linear matrix `M = [[a, b], [c, d]]` to the two standard unit basis vectors `i = (1, 0)` and `j = (0, 1)`:",
        "steps": [
            "`M \u00b7 (1, 0)^T = (a, c)^T` (**Column `1` of `M` is simply where `(1, 0)` lands!**) and `M \u00b7 (0, 1)^T = (b, d)^T` (**Column `2` of `M` is simply where `(0, 1)` lands!**)!",
            "Want `90\u00b0` anticlockwise rotation? `(1, 0) \u2192 (0, 1)` and `(0, 1) \u2192 (-1, 0)` \u21d2 instant matrix **`R_{90} = [[0, -1], [1, 0]]`** (`zero memorisation!`)!",
            "Even better: the unit `1 \u00d7 1` square maps to the parallelogram spanned by `(a, c)` and `(b, d)` of signed area **`ad - bc = det(M)`**!",
        ],
        "conjecture": "Two basis columns encode the fate of the ENTIRE coordinate plane, and `|det(M)|` is its exact area scale factor!",
    },
    "sections": [
        {
            "num": "13.1",
            "title": "2D Vectors, Position Vectors `AB = OB - OA` & Collinearity Proofs",
            "Badge": "CRITERION A, B, C  \u2666  SPACE  \u2666  STANDARD",
            "paragraphs": [
                "A **vector** possesses both **magnitude** `|v| = \u221a(x^2 + y^2)` and **direction** (unlike a scalar: mass, speed, temperature). Relative to origin `O`, point `A` has **position vector `OA = a`**, and the displacement from `A` to `B` is **`AB = AO + OB = b - a`** (**'head minus tail'**!).\n"
                "**Section / Ratio Theorem:** If `P` divides `AB` in ratio `AP : PB = p : q`, then `OP = OA + (p/(p+q))AB =` **`(q a + p b)/(p + q)`** (`midpoint p = q = 1 \u21d2 (a + b)/2`).\n"
                "**Collinearity Proof:** Show **`AB = \u03bb BC`** (`nonzero scalar \u03bb \u21d2 parallel`) AND explicitly state **'since `AB` and `BC` share common point `B`, `A, B, C` are collinear'**!",
            ],
            "key_terms": [
                ("Unit vector `v\u0302`", "Vector of length `1` in the direction of `v`: `v\u0302 = (1 / |v|) v`."),
                ("Collinear points", "Points lying on one line, proved via `AB = \u03bb BC` + shared point `B`."),
            ],
        },
        {
            "num": "13.2",
            "title": "`[EXTENDED]` 3D Vectors & The Scalar (`Dot`) Product `u \u00b7 v`",
            "Badge": "CRITERION A, C  \u2666  EQUIVALENCE  \u2666  [EXTENDED]",
            "paragraphs": [
                "In `\u211d^3`, `|u| = \u221a(u_1^2 + u_2^2 + u_3^2)`. Applying the Cosine Rule (`Ch 8!`) to `\u25b3OAB` with sides `|u|, |v|, |v - u|` proves the **Scalar Product Theorem**:\n"
                "**`u \u00b7 v = u_1 v_1 + u_2 v_2 + u_3 v_3 = |u| |v| cos \u03b8`** (`0\u00b0 \u2264 \u03b8 \u2264 180\u00b0`)!\n"
                "**Perpendicularity Test:** For non-zero vectors, **`u \u22a5 v \u21d4 cos \u03b8 = 0 \u21d4 u \u00b7 v = 0`**!",
            ],
        },
        {
            "num": "13.3",
            "title": "`[EXTENDED]` `2 \u00d7 2` Matrix Algebra, Determinant & Inverse `M^{-1}`",
            "Badge": "CRITERION A, C  \u2666  FORM  \u2666  [EXTENDED]",
            "paragraphs": [
                "Multiply row-by-column: `[[a, b], [c, d]] [[p, q], [r, s]] = [[ap + br, aq + bs], [cp + dr, cq + ds]]` (**`AB \u2260 BA` in general!**). Identity matrix **`I = [[1, 0], [0, 1]]`** leaves every vector unchanged.\n"
                "For `M = [[a, b], [c, d]]`, the **determinant** is **`det(M) = ad - bc`**. `M` is **invertible (non-singular)** iff **`det(M) \u2260 0`**, with:\n"
                "**`M^{-1} = (1 / (ad - bc)) [[d, -b], [-c, a]]`** (`swap main diagonal a \u2194 d, negate off-diagonal b, c`)!",
            ],
        },
        {
            "num": "13.4",
            "title": "`[EXTENDED]` Linear Geometric Transformations & Composition Order `BA`",
            "Badge": "CRITERION B, C  \u2666  REPRESENTATION  \u2666  [EXTENDED]",
            "paragraphs": [
                "Read columns from images of `(1, 0)` and `(0, 1)`:\n"
                "\u2022 Reflections: `x`-axis `[[1,0],[0,-1]]`; `y`-axis `[[-1,0],[0,1]]`; `y = x` `[[0,1],[1,0]]`; `y = -x` `[[0,-1],[-1,0]]`.\n"
                "\u2022 Anticlockwise rotation by `\u03b8` about `(0, 0)`: **`R_\u03b8 = [[cos \u03b8, -sin \u03b8], [sin \u03b8, cos \u03b8]]`** (`det = cos^2\u03b8 + sin^2\u03b8 = 1`!).\n"
                "\u2022 Enlargement `(0, 0)` factor `k`: `[[k, 0], [0, k]]` (`det = k^2`!).\n"
                "**Composition Order (`Just Like f(g(x))!`):** Applying transformation **`A` FIRST, then `B` SECOND** to vector `v` computes `B(Av) = (BA)v`—the combined matrix is **`BA`** (**right-to-left**!), and **`Area(Image) = |det(M)| \u00d7 Area(Object)`** (`det < 0` means orientation reversed, as in reflections)!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.coord_grid(c, x, y, w, h, polygon_pts=[(0, 0), (2, 0), (0, 2)], poly2_pts=[(0, 0), (4, 2), (2, 4)]),
                "h": 58,
                "cap": "[EXTENDED] Linear matrix transformation mapping right triangle area 2 to parallelogram-half area |det(M)| * 2.",
            },
        },
    ],
    "worked_examples": [
        {
            "title": "Deductive Vector Proof: Medians Intersect `2 : 1` (`Centroid Theorem`!)",
            "problem": "In `\u25b3OAB`, `OA = a` and `OB = b`. `M` is the midpoint of `OB` and `N` is the midpoint of `AB`. Point `G` divides `AM` in ratio `2 : 1` (`AG : GM = 2 : 1`). Express `OG` and `ON` in terms of `a, b` and prove `O, G, N` are collinear!",
            "steps": [
                ("Find `OM = (1/2)b`, `ON = (1/2)(a + b)`, and `AM = OM - OA = (1/2)b - a`", "`OG = OA + (2/3)AM = a + (2/3)((1/2)b - a) = (1/3)a + (1/3)b = (1/3)(a + b)`"),
                ("Compare `OG` and `ON`!", "`OG = (2/3) ON`! Since `OG` is a scalar multiple of `ON` and both pass through `O`, **`O, G, N` are collinear** (`with OG : GN = 2 : 1`) \u25a0"),
            ],
            "answer": "`OG = (1/3)(a + b) = (2/3)ON \u21d2 O, G, N` collinear",
            "check": "Symmetric `(1/3)(a + b)` proves ALL THREE medians concur at centroid `G`!",
        },
        {
            "title": "Velocity Resultant & True Ground Speed (`Airspeed + Wind`)",
            "problem": "A drone flies with airspeed vector `v_a = (12, 16) m/s` while a crosswind blows at `w = (3, -8) m/s`. Find the resultant ground velocity `v_g`, ground speed `|v_g|`, and unit vector in the direction of travel.",
            "steps": [
                ("Add vector components", "`v_g = v_a + w = (12 + 3, 16 - 8) = (15, 8) m/s`"),
                ("Compute magnitude & unit vector", "`|v_g| = \u221a(15^2 + 8^2) = \u221a289 = 17 m/s`; unit vector `= (15/17, 8/17)`"),
            ],
            "answer": "`v_g = (15, 8) m/s`, ground speed `17 m/s`, unit vector `(15/17, 8/17)`",
            "check": "`(15/17)^2 + (8/17)^2 = (225 + 64)/289 = 1` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Angle Between 3D Vectors via Scalar Product",
            "problem": "Find the interior angle `\u2220BAC` (`1 d.p.`) of 3D triangle `A(1, 2, -1)`, `B(3, 1, 1)`, `C(0, 4, 1)`.",
            "steps": [
                ("Form BOTH vectors radiating OUT from vertex `A` (`AB` and `AC`!)", "`AB = (2, -1, 2)` (`|AB| = 3`); `AC = (-1, 2, 2)` (`|AC| = 3`)"),
                ("Compute `cos A = (AB \u00b7 AC) / (|AB||AC|)`", "`AB \u00b7 AC = (2)(-1) + (-1)(2) + (2)(2) = -2 - 2 + 4 = 0 \u21d2 cos A = 0 \u21d2 \u2220BAC = 90.0\u00b0`!"),
            ],
            "answer": "`\u2220BAC = 90.0\u00b0` (`isosceles right triangle in 3D!`)",
            "check": "Using `BA` with `AC` (`tail-to-head`) instead of `AB` with `AC` (`tail-to-tail`) flips the sign of `cos A` (`180\u00b0 - \u03b8`)!",
        },
        {
            "title": "`[EXTENDED]` Solving a `2 \u00d7 2` Linear System via Matrix Inverse `M^{-1}`",
            "problem": "Use a matrix inverse to solve `5x + 2y = 16` and `3x + 2y = 12`.",
            "steps": [
                ("Write `M X = B` with `M = [[5, 2], [3, 2]]`", "`det(M) = 5(2) - 2(3) = 4 \u21d2 M^{-1} = (1/4)[[2, -2], [-3, 5]]`"),
                ("Multiply `X = M^{-1} B`", "`X = (1/4)[[2(16) - 2(12)], [-3(16) + 5(12)]] = (1/4)[[8], [12]] = [[2], [3]]`"),
            ],
            "answer": "`x = 2, y = 3`",
            "check": "`5(2)+2(3) = 16` and `3(2)+2(3) = 12` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Composite Matrix Order (`First A, Then B \u2192 BA`!)",
            "problem": "Find the single `2 \u00d7 2` matrix representing reflection in the `x`-axis (`A`) followed by `90\u00b0` anticlockwise rotation about `(0, 0)` (`B`), and identify the single equivalent transformation.",
            "steps": [
                ("Multiply **`BA`** (`B` on the left, `A` on the right!)", "`B A = [[0, -1], [1, 0]] [[1, 0], [0, -1]] = [[0, 1], [1, 0]]`"),
                ("Inspect images `(1,0) \u2192 (0,1)` & `(0,1) \u2192 (1,0)` (`det = -1`)", "Single transformation: **reflection in the line `y = x`**!"),
            ],
            "answer": "`BA = [[0, 1], [1, 0]]` (`reflection in y = x`; note `AB = [[0, -1], [-1, 0]]` is reflection in `y = -x`!)",
            "check": "Test `(2, 1) \u2192_A (2, -1) \u2192_B (1, 2)`—swaps `x` and `y` (`reflection in y = x`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Recovering Original Polygon Area Using `|det(M)|`",
            "problem": "Under `M = [[3, -1], [2, 2]]`, triangle `T` maps to image `T'` of area `40 cm^2`. Find the area of original triangle `T`.",
            "steps": [
                ("Compute `det(M)`", "`det(M) = (3)(2) - (-1)(2) = 6 + 2 = 8`"),
                ("Use `Area(T') = |det(M)| \u00d7 Area(T)`", "`40 = 8 \u00d7 Area(T) \u21d2 Area(T) = 5 cm^2`"),
            ],
            "answer": "`Area(T) = 5 cm^2`",
            "check": "Never use `|det M|^2`—`det(M)` ALREADY multiplies two dimensions (`ad - bc`), so `|det M|` IS the area factor!",
        },
    ],
    "mispractices": [
        {"title": "Writing `AB = a - b` Instead of `AB = b - a` (`Head Minus Tail`!)!", "work": "`A(1, 4), B(5, 2) \u21d2 AB = (-4, 2)`.", "prompt": "Start at `A`, go via `O` to `B`: `AO + OB = -a + b = b - a`!", "fix": "Destination minus start: **`AB = OB - OA = (4, -2)`**."},
        {"title": "Multiplying `AB` Instead of `BA` for '`A` Followed by `B`'!", "work": "Computed `AB` when `A` acts first and `B` second.", "prompt": "`A` acts on column vector `v` first (`Av`), then `B` acts on the result: `B(Av) = (BA)v`!", "fix": "Write matrices right-to-left matching function composition `(B \u2218 A)(v)`."},
        {"title": "Squaring `det(M)` for Area Scale Factor!", "work": "`det(M) = 3 \u21d2 Area' = 3^2 \u00d7 Area`.", "prompt": "For enlargement `[[k,0],[0,k]]`, `det = k^2` ALREADY has the square built in!", "fix": "`Area(Image) = |det(M)| \u00d7 Area(Object)` (not `(det M)^2`!)."},
        {"title": "Saying `u \u00b7 v` Is a Vector `(u_1 v_1, u_2 v_2, u_3 v_3)`!", "work": "Left `(2, -1, 2) \u00b7 (-1, 2, 2)` as `(-2, -2, 4)`.", "prompt": "It is called the **SCALAR** product because you **sum** the component products into ONE number!", "fix": "`u \u00b7 v = -2 + (-2) + 4 = 0` (`a scalar!`)."},
        {"title": "Computing `\u2220BAC` Using `BA \u00b7 AC` Instead of `AB \u00b7 AC`!", "work": "Used incoming vector `BA` with outgoing `AC`, getting `180\u00b0 - A`.", "fix": "Both vectors must point **AWAY from vertex `A`** (`AB` and `AC`)."},
        {"title": "Stopping Collinearity Proof at `AB = 2 BC` Without Naming Shared Point `B`!", "work": "Wrote `AB = 2 BC`, Q.E.D.", "prompt": "`AB = 2 CD` only proves **parallel lines**!", "fix": "Add: *'Since `AB \u2225 BC` and both share point `B`, `A, B, C` are collinear.'*"},
        {"title": "Forgetting to Swap `a \u2194 d` OR Negate `b, c` in `M^{-1}`!", "work": "Negated `a, d` instead of `b, c`.", "fix": "Always check `M M^{-1} = I = [[1, 0], [0, 1]]` in `5` seconds!"},
        {"title": "Adding Speeds `|v_a| + |w|` Instead of Adding Vectors First `|v_a + w|`!", "work": "`20 + \u221a73 \u2260 17 m/s`!", "fix": "Triangle inequality `|u + v| \u2264 |u| + |v|`: add components FIRST, then take magnitude."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Cauchy–Schwarz Inequality `(u \u00b7 v)^2 \u2264 |u|^2 |v|^2` in One Line!",
        "problem": "Use `u \u00b7 v = |u||v| cos \u03b8` and `-1 \u2264 cos \u03b8 \u2264 1` to prove `(a_1 b_1 + a_2 b_2 + a_3 b_3)^2 \u2264 (a_1^2 + a_2^2 + a_3^2)(b_1^2 + b_2^2 + b_3^2)` for all real numbers—and state when equality holds!",
        "hint": "Square `|u \u00b7 v| = |u||v| |cos \u03b8| \u2264 |u||v|`!",
        "solution_outline": "Since `cos^2\u03b8 \u2264 1`, `(u \u00b7 v)^2 = |u|^2 |v|^2 cos^2\u03b8 \u2264 |u|^2 |v|^2`, with equality iff `cos \u03b8 = \u00b11` (`u` and `v` parallel)!",
    },
    "applications_title": "Aviation Crosswind Navigation, 3D Game-Engine GPU Shaders, Robotics Kinematics & Structural Force Equilibrium",
    "idu": ("Design & Computer Science (3D Graphics Ray-Tracing Illumination)", "Computing diffuse surface brightness on every screen pixel via Lambert's Cosine Law `Brightness = max(0, n\u0302 \u00b7 l\u0302)` using the unit-vector dot product!"),
    "service": "Personal Project: Programming an interactive `2 \u00d7 2` matrix transformation visualizer in Python/GeoGebra for younger MYP 3 geometry students.",
    "rubrics": default_rubrics(9, "Matrix Transformation Invariants & Vector Geometry Proofs"),
    "summary": [
        "Displacement & ratio: `AB = b - a`; internal division `AP : PB = p : q \u21d2 OP = (qa + pb)/(p + q)`.",
        "**`[EXTENDED]`** Scalar product: `u \u00b7 v = \u03a3 u_i v_i = |u||v|cos \u03b8`; non-zero `u \u22a5 v \u21d4 u \u00b7 v = 0`.",
        "**`[EXTENDED]`** `2 \u00d7 2` matrix `M = [[a, b], [c, d]]`: `det(M) = ad - bc`, `M^{-1} = (1/det M)[[d, -b], [-c, a]]` (`det M \u2260 0`).",
        "**`[EXTENDED]`** Geometry: columns of `M` are images of `(1,0)` & `(0,1)`; `'A then B' = BA`; `Area' = |det M| \u00d7 Area`.",
    ],
    "glossary": [
        ("Position vector", "Vector `OA` from fixed origin `O` to point `A`."),
        ("Scalar (dot) product", "`u \u00b7 v = |u||v|cos \u03b8`, scalar measuring directional alignment (`0` iff orthogonal)."),
        ("Determinant `det(M)`", "`ad - bc` for a `2 \u00d7 2` matrix; signed area scale factor (`0` iff singular)."),
        ("Singular matrix", "Matrix with `det(M) = 0` (collapses plane onto a line/point; no inverse exists)."),
    ],
    "reflections": [
        "Why does watching ONLY `(1, 0)` and `(0, 1)` let you write down ANY reflection, rotation, or shear matrix in `5` seconds?",
        "How does Lambert's dot product `n\u0302 \u00b7 l\u0302` shade millions of triangles inside every animated film and video game?",
        "Why do both composite functions `(B \u2218 A)(x)` (`Ch 4`) and composite matrices `BA` (`Ch 9`) act right-to-left?",
        "Next in Chapter 14: **Standard Deviation, Linear Coding, Correlation, Regression & the Normal Curve**!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
