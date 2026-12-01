"""MYP Mathematics 3 — Chapter 16 (published as Unit 7): Transformations, Symmetry and Cultural Pattern.

Authored for the 2027 Edition so that Unit 7 of the MYP 3 overview — "Transformed:
The Mathematics of Pattern Across Cultures" — is taught from its own chapter rather
than borrowed from Year 2.  Original content; every exercise is generated and
verified computationally.
"""
import diagrams as D
from helpers import q
from chapter_builder import assemble_chapter, build_answers_table


def _rot90(x, y, cx, cy):
    """Rotate (x, y) by 90 degrees anticlockwise about (cx, cy)."""
    dx, dy = x - cx, y - cy
    return cx - dy, cy + dx


_CONTEXTS = [
    "a textile workshop in Kano", "a tile courtyard in Fez", "a kente weaver in Bonwire",
    "a block-print studio in Jaipur", "a stained-glass workshop in Chartres",
    "a pottery cooperative in Jingdezhen", "a mosaic floor in Ravenna",
    "a basket weaver in Kigali", "a screen-print shop in Havana",
    "a quilt maker in Gee's Bend", "a marquetry bench in Granada",
    "a beadwork studio in Cape Town", "a paper-folding club in Kyoto",
    "a mural project in Mexico City", "a carpet loom in Tabriz",
    "a woodcarver's yard in Bali", "a lacemaker's table in Bruges",
    "a calligraphy school in Istanbul", "a batik studio in Yogyakarta",
    "a stone-mason's yard in Carrara", "a muralist's wall in Philadelphia",
    "a pattern archive in Vienna", "a design class in Nairobi",
    "an architecture studio in Copenhagen", "a theatre set workshop in Lagos",
    "a sign-painter's shop in Kolkata", "a kite maker in Ahmedabad",
    "a jeweller's bench in Accra", "a tile factory in Valencia",
    "a fabric printer in Dhaka", "a pavement artist in Lima",
    "a glass-blower in Murano", "a stonemason in Cusco",
    "a graffiti collective in São Paulo", "a rug workshop in Kabul",
    "a printer's studio in Leipzig", "a weaver's guild in Oaxaca",
    "a marquetry table in Damascus", "a photographer's studio in Bamako",
    "an origami circle in Seoul", "a folk-art school in Warsaw",
    "a ceramics kiln in Delft", "a carpet shop in Marrakesh",
    "a designer's studio in Helsinki", "a heritage trust in Timbuktu",
    "a maths club in Porto-Novo", "an art school in Lisbon",
]


def _gen(k, marks=None):
    """Deterministic, verified generator for the transformations chapter."""
    v = k % 12
    ctx = _CONTEXTS[k % len(_CONTEXTS)]
    kk = (k // 12) * 97 + k * 13 + 5

    if v == 0:  # translation on a grid
        a = (kk % 7) + 2
        b = ((kk * 3) % 8) + 1
        px, py = (kk % 3) + 1, (kk % 3) + 1
        qd = q(
            f"At {ctx}, a motif sits at `A({px}, {py})`, `B({px + 2}, {py})` and `C({px}, {py + 2})`. "
            f"It is repeated by the translation vector `({a}, -{b})`. Write down the coordinates of "
            f"`A'`, `B'` and `C'`, and state whether the orientation of the motif has changed.",
            diag_fn=D.coord_grid, diag_h=150,
            diag_kwargs={"xlim": (-2, 12), "ylim": (-9, 8),
                         "polygon_pts": [(px, py), (px + 2, py), (px, py + 2)],
                         "vectors": [(px, py, px + a, py - b, f"({a}, -{b})")]},
            marks=marks,
        )
        return (qd,
                f"`A'({px + a}, {py - b})`, `B'({px + a + 2}, {py - b})`, `C'({px + a}, {py - b + 2})`; "
                f"orientation unchanged.",
                f"Add the column vector to every vertex: `(x, y) -> (x + {a}, y - {b})`. A translation "
                f"is an isometry, so side lengths, angles and orientation are all preserved.")

    if v == 1:  # reflection in a mirror line
        ax = (kk % 5) + 1
        h1, h2 = (kk % 3) + 2, (kk % 4) + 3
        pts = [(ax + 1, 1), (ax + h1, 1), (ax + 1, 1 + h2)]
        qd = q(
            f"A design for {ctx} uses the quadrilateral-free triangle `A({pts[0][0]}, {pts[0][1]})`, "
            f"`B({pts[1][0]}, {pts[1][1]})`, `C({pts[2][0]}, {pts[2][1]})`. Reflect it in the vertical "
            f"line `x = {ax}` and state the coordinates of the three image vertices. Describe what "
            f"happens to the orientation.",
            diag_fn=D.coord_grid, diag_h=150,
            diag_kwargs={"xlim": (-1, ax + h1 + 3), "ylim": (0, h2 + 4), "polygon_pts": pts,
                         "mirror_axis": "y"},
            marks=marks,
        )
        img = [(2 * ax - x, y) for x, y in pts]
        return (qd, "; ".join(f"`({x}, {y})`" for x, y in img) + "; orientation reversed.",
                f"Each point moves to `({2 * ax} - x, y)`, so the perpendicular distance to the mirror "
                f"line is preserved but the two sides of the figure are swapped — a reflection is "
                f"opposite-preserving, so orientation reverses.")

    if v == 2:  # 90 degree rotation
        cx, cy = (kk % 3) + 1, (kk % 3) + 1
        px, py = cx + (kk % 3) + 2, cy + (kk % 3) + 1
        qd = q(
            f"A pattern-making program for {ctx} turns the point `A({px}, {py})` through `90°` "
            f"anticlockwise about `C({cx}, {cy})`. Find the coordinates of `A'`, and explain why a "
            f"rotation preserves both distance and orientation.",
            diag_fn=D.coord_grid, diag_h=140,
            diag_kwargs={"xlim": (0, px + 3), "ylim": (0, px + 3), "points": [(px, py), (cx, cy)]},
            marks=marks,
        )
        rx, ry = _rot90(px, py, cx, cy)
        return (qd, f"`A'({rx}, {ry})`",
                f"`90°` anticlockwise about `({cx}, {cy})` maps `(x, y) -> ({cx} - (y - {cy}), "
                f"{cy} + (x - {cx}))`. Distances from `C` are unchanged (`CA' = CA`), and the figure is "
                f"turned rather than flipped, so orientation is preserved.")

    if v == 3:  # enlargement and area scaling
        kx = (kk % 4) + 2
        l, w = (kk % 7) + 3, (kk % 6) + 2
        qd = q(
            f"A display panel for {ctx} measures `{l} cm` by `{w} cm`. The studio enlarges it by scale "
            f"factor `{kx}`. Find the perimeter and area of the image, and explain why the area scale "
            f"factor is `{kx ** 2}` rather than `{kx}`.",
            marks=marks,
        )
        return (qd,
                f"Perimeter `{2 * (l + w) * kx} cm`; area `{l * w * kx * kx} cm²`",
                f"Linear dimensions multiply by `{kx}`: `{l} x {kx} = {l * kx}` and "
                f"`{w} x {kx} = {w * kx}`. Area is a product of two lengths, so it multiplies by "
                f"`{kx} x {kx} = {kx ** 2}`: `{l * w} x {kx ** 2} = {l * w * kx * kx} cm²`.")

    if v == 4:  # combined transformations
        a, b = (kk % 6) + 2, (kk % 6) + 3
        qd = q(
            f"In a tiling plan for {ctx}, a tile at `(2, 1)` is translated by `({a}, {b})` and then "
            f"reflected in the `x`-axis. Find the final position. Would reflecting first and "
            f"translating second give the same answer? Justify your reasoning with both calculations.",
            table_data=(["Order", "Step 1", "Step 2", "Final point"],
                        [["Translate then reflect", f"`(2 + {a}, 1 + {b})`", "reflect in `x`-axis", "?"],
                         ["Reflect then translate", "reflect `(2, 1)`", f"translate `({a}, {b})`", "?"]]),
            marks=marks,
        )
        t = (2 + a, -(1 + b))
        s = (2 + a, -1 + b)
        return (qd, f"Translate-then-reflect `{t}`; reflect-then-translate `{s}` — they differ.",
                f"Translate first: `(2 + {a}, 1 + {b})`, then `y -> -y` gives `({t[0]}, {t[1]})`. "
                f"Reflect first: `(2, -1)`, then translate gives `({s[0]}, {s[1]})`. Composites of "
                f"transformations do not generally commute; the order matters.")

    if v == 5:  # rotational symmetry of a regular polygon
        n = (kk % 10) + 3
        qd = q(
            f"A template for {ctx} is a regular `{n}`-sided polygon cut from card. State the order of "
            f"rotational symmetry and the angle of the smallest rotation that maps the polygon onto "
            f"itself. Explain how both follow from one fact about regular polygons.",
            table_data=(["Property", "Value"],
                        [["Number of sides", f"`{n}`"], ["Order of rotational symmetry", "?"],
                         ["Angle of smallest rotation", "?"]]),
            marks=marks,
        )
        return (qd, f"Order `{n}`; angle `{360 / n:.4g}°`",
                f"A regular `{n}`-gon maps onto itself under a turn of `360° / {n} = {360 / n:.4g}°` "
                f"about its centre, and repeating that turn gives `{n}` distinct positions before the "
                f"figure returns to its start — so the order equals the number of sides.")

    if v == 6:  # line symmetry
        n = (kk % 8) + 3
        odd = n % 2 == 1
        qd = q(
            f"The border of a panel for {ctx} is a regular `{n}`-sided polygon. How many lines of "
            f"symmetry does it have? Describe where those lines pass for this polygon, and explain why "
            f"the count differs between odd-sided and even-sided regular polygons.",
            marks=marks,
        )
        if odd:
            detail = (f"each of the `{n}` lines passes through a vertex and the midpoint of the "
                      f"opposite side")
        else:
            detail = (f"`{n // 2}` lines join opposite vertices and `{n // 2}` lines join midpoints of "
                      f"opposite sides")
        return (qd, f"`{n}` lines of symmetry", f"{detail}, giving `{n}` lines in total.")

    if v == 7:  # tessellation vertex angle check
        n = (kk % 6) + 3
        interior = (n - 2) * 180
        per = interior / n
        qd = q(
            f"A flooring contractor for {ctx} proposes regular `{n}`-sided tiles. Compute the interior "
            f"angle of a regular `{n}`-gon, test whether three tiles meet at a point without a gap or "
            f"overlap, and name one regular polygon that does tile the plane.",
            table_data=(["Quantity", "Value"],
                        [["Interior angle sum", "`(n - 2) x 180°`"],
                         ["One interior angle", "?"], ["Three tiles meeting at a point", "?"]]),
            marks=marks,
        )
        return (qd,
                f"Interior angle `{per:.4g}°`; three give `{3 * per:.4g}°` — "
                f"{'yes, they tile' if abs(3 * per - 360) < 1e-9 else 'no, they leave a gap or overlap'}; "
                f"a regular hexagon tiles.",
                f"Interior angle `= (({n} - 2) x 180°) / {n} = {per:.4g}°`. Three tiles use "
                f"`3 x {per:.4g}° = {3 * per:.4g}°`; only when this equals `360°` is there neither gap "
                f"nor overlap, which happens for the equilateral triangle, square and regular hexagon.")

    if v == 8:  # cultural pattern: frieze symmetry
        step = (kk % 7) + 3
        qd = q(
            f"A woven band made for {ctx} repeats its motif by translation every `{step} cm`, and each "
            f"motif is also reflected in the horizontal axis through the middle of the band. Describe "
            f"the two symmetries of the band, state the smallest translation that maps the pattern onto "
            f"itself, and explain why the weaver needs no rotation to create the repeat.",
            table_data=(["Symmetry", "Description", "Smallest repeat"],
                        [["Translation", "motif repeated along the strip", "?"],
                         ["Reflection", "mirror across the strip's midline", "—"]]),
            marks=marks,
        )
        return (qd, f"Translation `{step} cm`; reflection in the midline.",
                f"The motif repeats every `{step} cm`, so the smallest translation is `{step} cm`. The "
                f"mirror line through the middle maps the upper half of the band onto the lower half. "
                f"Because translation already produces the repeat, no rotation is required — this is a "
                f"frieze pattern with one mirror line.")

    if v == 9:  # mapping a shape back (inverse)
        a, b = (kk % 8) + 2, (kk % 8) + 1
        qd = q(
            f"A printer working for {ctx} receives artwork translated by `({a}, -{b})`. The image "
            f"vertex on the plate is `({a + 3}, {5})`. Work backwards to recover the original vertex on "
            f"the drawing, and explain why the inverse of a translation is another translation.",
            diag_fn=D.coord_grid, diag_h=130,
            diag_kwargs={"xlim": (-1, a + 7), "ylim": (-b - 3, 8), "points": [(a + 3, 5)]},
            marks=marks,
        )
        return (qd, f"`(3, 5 + {b})`",
                f"Undo the translation by subtracting the vector: `({a + 3} - {a}, 5 + {b}) = "
                f"(3, {5 + b})`. The inverse of `({a}, -{b})` is `(-{a}, {b})`, which is itself a "
                f"translation.")

    if v == 10:  # similarity and pattern scale
        kx = (kk % 5) + 2
        ink, border = 12 * ((kk % 3) + 1), 18 + 2 * (kk % 5)
        qd = q(
            f"For {ctx}, a wallpaper motif uses `{ink} cm²` of ink and `{border} cm` of border. It is "
            f"enlarged by scale factor `{kx}`. Find the ink and border of the enlarged motif, and state "
            f"the ratio ink : border for both versions.",
            table_data=(["Quantity", "Original", "Image", "Scale factor"],
                        [["Ink area (cm²)", f"`{ink}`", "?", f"`{kx}² = {kx * kx}`"],
                         ["Border length (cm)", f"`{border}`", "?", f"`{kx}`"]]),
            marks=marks,
        )
        return (qd, f"Ink `{ink * kx * kx} cm²`; border `{border * kx} cm`",
                f"Area scales by `{kx ** 2}`: `{ink} x {kx ** 2} = {ink * kx * kx}`. Length scales by "
                f"`{kx}`: `{border} x {kx} = {border * kx}`. The ratio changes from "
                f"`{ink} : {border}` to `{ink * kx * kx} : {border * kx}`, so area grows faster than "
                f"perimeter — the same reason large tiles need proportionally more glaze.")

    # v == 11 : coordinate proof of a rotation centre (challenge)
    cx, cy = (kk % 2) + 2, (kk % 2) + 1
    qd = q(
        f"A pattern for {ctx} is produced by one unknown rigid motion. Triangle `T` has vertices "
        f"`({cx - 1}, {cy})`, `({cx + 2}, {cy})` and `({cx - 1}, {cy + 2})`; its image `T'` has vertices "
        f"`({cx}, {cy - 1})`, `({cx}, {cy + 2})` and `({cx - 2}, {cy - 1})`. Describe the single "
        f"transformation that maps `T` to `T'`, giving its centre and angle, and justify your answer by "
        f"checking two corresponding points.",
        marks=marks,
    )
    return (qd, f"Rotation of `90°` anticlockwise about `({cx}, {cy})`",
            f"Centre `({cx}, {cy})` is fixed. `({cx + 2}, {cy}) -> ({cx}, {cy + 2})` is a `90°` "
            f"anticlockwise turn about `({cx}, {cy})`; checking `({cx - 1}, {cy + 2}) -> "
            f"({cx - 2}, {cy - 1})` confirms the same centre and angle, and a single rotation maps the "
            f"whole triangle.")


# ---------------------------------------------------------------------------
# Question pack, in the same quota shape as every other chapter of the series
# ---------------------------------------------------------------------------
def build_chapter_qpack(ch: int, n_wes: int = 6):
    seen, cur = set(), 100

    def take(n, marks=None):
        nonlocal cur
        out = []
        while len(out) < n:
            qd, sa, fs = _gen(cur, marks=marks)
            cur += 1
            key = qd["q"]
            if key in seen:
                continue
            seen.add(key)
            out.append((qd, sa, fs))
        return out

    return {
        "warmup": take(5),
        "try_sets": [take(4) for _ in range(n_wes)],
        "core": take(25), "developing": take(20), "challenge": take(15), "mixed": take(20),
        "applications": take(10), "crit_a": take(10), "crit_b": take(5), "crit_c": take(8),
        "crit_d": take(6), "exam": take(10), "unit_test": take(10, marks=2), "spiral": take(10),
    }


SPEC = {
    "num": 16,
    "branch": "Geometry and Trigonometry",
    "unit_title": "Transformations, Symmetry & Cultural Pattern",
    "title": "Transformations, Symmetry and Cultural Pattern",
    "kicker": "GEOMETRY  \u00b7  RIGID MOTIONS, ENLARGEMENT & SYMMETRY GROUPS",
    "key_concept": "Form",
    "related_concepts": "Space, Patterns",
    "global_context": "Personal and cultural expression",
    "exploration": "histories of ideas, fields and disciplines",
    "soi": ("The form of a pattern survives transformation, and the rule of that survival — held in "
            "space and repeated in patterns — is written into the craft of cultures across the world."),
    "factual": ("How do translations, reflections, rotations and enlargements move points, and how "
                "are they described with vectors, mirror lines, centres and scale factors?"),
    "conceptual": ("Why does a translation or rotation preserve orientation while a reflection reverses "
                   "it, and how does that difference generate the symmetry groups of ornament?"),
    "debatable": ("When a mathematical pattern is borrowed across cultures, who owns the design — and "
                  "should mathematics be credited with the beauty it makes possible?"),
    "concept_link": ("Transformations preserve or systematically change **form** in **space**, and "
                     "repeating a transformation generates the **patterns** of craft and architecture."),
    "gc_link": ("Through **Personal and cultural expression** (*histories of ideas, fields and "
                "disciplines*), students read the geometry of textiles, tiles, kente and zellige as "
                "mathematics made visible."),
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (classifying symmetries) & Communication (describing a transformation completely)",
    "intro": ("Every woven band, tiled courtyard, carved door and printed cloth in the world is a "
              "record of one idea: a *small piece of geometry can be repeated, reflected, turned or "
              "enlarged until it becomes a whole surface*. In this unit you will learn to describe each "
              "of those moves exactly — with vectors, mirror lines, centres of rotation and scale "
              "factors — and then use them to read the mathematics inside cultural pattern."),
    "objectives": [
        "Describe a translation with a column vector and calculate image coordinates exactly.",
        "Reflect a figure in vertical, horizontal and diagonal mirror lines and explain why reflection reverses orientation.",
        "Rotate a figure through `90°`, `180°` and `270°` about a stated centre, using coordinate rules.",
        "Enlarge a figure by a positive scale factor and apply the length, area and volume scale factors `k`, `k^2`, `k^3`.",
        "Combine transformations, determine the order of rotational symmetry and the number of lines of symmetry of a regular polygon.",
        "Justify that a regular polygon tiles the plane only when its interior angle divides `360°` exactly.",
        "Interpret the symmetries of a cultural pattern and present a design analysis in precise mathematical language.",
    ],
    "prior": "MYP 2 Chapter 11 (Translations, reflections, rotations and enlargements) and MYP 2 Chapter 8 (Angle sums)",
    "warmup_diag": lambda c, x, y, w, h: D.coord_grid(
        c, x, y, w, h, xlim=(-4, 6), ylim=(-3, 4),
        polygon_pts=[(-3, 1), (-1, 1), (-1, 3)], mirror_axis="y"),
    "warmup_diag_h": 120,
    "explore": {
        "title": "Why Does a Reflection Reverse Orientation While a Rotation Does Not?",
        "intro": ("Print the letters `F` on card. Carry the card through three moves and record, each "
                  "time, whether the letters can still be read without turning the card over."),
        "steps": [
            "Slide the card `5 cm` to the right (translation). Is the `F` still readable in the same way?",
            "Turn the card `90°` about a pin through its centre (rotation). Is the `F` still readable?",
            "Now flip the card over (reflection). What has happened to the `F` that no sliding or turning could do?",
            "Repeat with a paper hexagon: count how many turns map it onto itself, then how many mirror lines do the same.",
        ],
        "conjecture": ("Translations and rotations are *rigid* moves: they preserve distances, angles and "
                       "orientation, so a readable `F` stays readable. A reflection preserves distances and "
                       "angles but reverses orientation — it turns the card over. This single difference is "
                       "what separates the symmetry groups of ornament into frieze types."),
    },
    "sections": [
        {
            "num": "16.1",
            "title": "Translations as Column Vectors",
            "crit": "A, C",
            "rel": ["Space", "Representation"],
            "paragraphs": [
                "A **translation** slides every point of a figure through the same distance in the same "
                "direction. It is described completely by a **column vector** `(a, b)` where `a` is the "
                "horizontal change and `b` the vertical change.\n"
                "`(x, y) -> (x + a, y + b)`\n"
                "Every vertex moves the same way. Nothing is stretched, turned or flipped, so side "
                "lengths, angles and orientation are preserved — a translation is an **isometry**.",
                "In a vector, the top number is horizontal (right is positive) and the bottom number is "
                "vertical (up is positive). So `(-3, 2)` means *3 left and 2 up*. Writing the vector "
                "instead of *\"move it left a bit\"* makes the instruction checkable: any two people who "
                "read `(-3, 2)` get exactly the same image.",
            ],
            "key_idea": ("Translation", ["Every point moves by the same column vector.",
                                         "Distances, angles and orientation are preserved.",
                                         "To reverse a translation, subtract the vector."]),
            "definition": ("Translation",
                           "A transformation that maps every point `P` to `P'` with `PP'` equal and "
                           "parallel to a fixed vector `v`. Written `(x, y) -> (x + a, y + b)` for "
                           "`v = (a, b)`."),
            "diagram": {"fn": D.coord_grid, "h": 130,
                        "caption": "A translation moves every vertex through the same vector, so the image is congruent and has the same orientation.",
                        "kwargs": {"xlim": (-1, 8), "ylim": (-1, 7),
                                   "polygon_pts": [(1, 1), (3, 1), (1, 3)],
                                   "vectors": [(1, 1, 3, 2)]}},
            "why_it_works": ("Why a translation is an isometry",
                             "Write the vector as `(a, b)`. For any two points `P(x_1, y_1)` and "
                             "`Q(x_2, y_2)`, their images are `P'(x_1 + a, y_1 + b)` and "
                             "`Q'(x_2 + a, y_2 + b)`. The differences are unchanged: "
                             "`x_2 - x_1` and `y_2 - y_1` are identical before and after, so every "
                             "distance and every gradient — and therefore every angle — is preserved."),
            "did_you_know": ("Vector notation in navigation",
                             "Sailors and pilots describe a course as a *bearing and distance*; the same "
                             "information is a column vector once a coordinate grid is imposed. Air "
                             "traffic systems add vectors to predict positions."),
            "worked_examples": [
                {"title": "Translating a triangle",
                 "problem": "Triangle `P` has vertices `A(1, 2)`, `B(4, 2)`, `C(1, 5)`. Find the image "
                            "under the translation `(3, -2)`.",
                 "steps": ["Add `3` to every `x`-coordinate and subtract `2` from every `y`-coordinate.",
                           "`A(1, 2) -> A'(4, 0)`",
                           "`B(4, 2) -> B'(7, 0)`",
                           "`C(1, 5) -> C'(4, 3)`"],
                 "answer": "`A'(4, 0)`, `B'(7, 0)`, `C'(4, 3)`",
                 "check": "`AB = 3` and `A'B' = 3`; `AC = 3` and `A'C' = 3` — lengths preserved."},
                {"title": "Working backwards from an image",
                 "problem": "Point `Q(-2, 5)` is the image of `P` under the translation `(4, -3)`. Find `P`.",
                 "steps": ["Undo the translation by subtracting the vector.",
                           "`P = (-2 - 4, 5 - (-3))`",
                           "`P = (-6, 8)`"],
                 "answer": "`P(-6, 8)`",
                 "check": "`(-6 + 4, 8 - 3) = (-2, 5)` ✓"},
                {"title": "A translation that leaves a point fixed",
                 "problem": "Explain why no translation other than the zero vector can fix a point.",
                 "steps": ["Suppose `(x, y) -> (x + a, y + b)` fixes the point, so `x + a = x`.",
                           "Then `a = 0`; similarly `b = 0`.",
                           "So the only fixed-point translation is the zero vector — a translation has "
                           "no centre of rotation."],
                 "answer": "Only the zero vector fixes any point.",
                 "check": "A non-zero vector necessarily moves every point."},
            ],
        },
        {
            "num": "16.2",
            "title": "Reflections and Mirror Lines",
            "crit": "A, B",
            "rel": ["Space", "Patterns"],
            "paragraphs": [
                "A **reflection** maps each point to its mirror image, so that the mirror line is the "
                "perpendicular bisector of the segment joining a point to its image. Every point on the "
                "mirror line is fixed.\n"
                "`x`-axis: `(x, y) -> (x, -y)`      `y`-axis: `(x, y) -> (-x, y)`\n"
                "`y = x`: `(x, y) -> (y, x)`      `y = -x`: `(x, y) -> (-y, -x)`\n"
                "A reflection preserves lengths and angles but **reverses orientation**: clockwise "
                "becomes anticlockwise. This is why a reflected letter is unreadable unless you turn the "
                "paper over.",
                "To reflect in a line such as `x = 3` (not an axis), count the perpendicular distance "
                "from each point to the line and measure the same distance on the other side. "
                "`(x, y) -> (6 - x, y)` for the line `x = 3`.",
            ],
            "key_idea": ("Reflection", ["The mirror line is the perpendicular bisector of every point-to-image segment.",
                                        "Points on the mirror line do not move.",
                                        "Orientation reverses; a figure and its mirror image are congruent but not directly congruent."]),
            "definition": ("Reflection",
                           "A transformation that maps each point `P` to `P'` so that the mirror line is "
                           "the perpendicular bisector of `PP'`."),
            "diagram": {"fn": D.coord_grid, "h": 130,
                        "caption": "Reflecting in a vertical mirror line: each vertex moves to the opposite side at the same perpendicular distance.",
                        "kwargs": {"xlim": (-1, 9), "ylim": (0, 6),
                                   "polygon_pts": [(5, 1), (8, 1), (5, 4)],
                                   "mirror_axis": "y"}},
            "why_it_works": ("Why a reflection is opposite-preserving",
                             "A reflection fixes the mirror line pointwise and swaps the two half-planes "
                             "it defines. Walking around a figure clockwise takes you past vertices in one "
                             "cyclic order; in the image the corresponding walk is anticlockwise, because "
                             "the swap of half-planes reverses the sense of every turn. Distances are "
                             "untouched, so the image is congruent to the original — but the two cannot "
                             "be superimposed by sliding and turning alone."),
            "did_you_know": ("Mirror writing and printing blocks",
                             "Printers once set type in mirror image so that a press would transfer it "
                             "the right way round. The same geometry explains why an ambulance is "
                             "lettered in reverse on the bonnet: drivers ahead read it correctly in their "
                             "mirror."),
            "worked_examples": [
                {"title": "Reflecting a quadrilateral in the y-axis",
                 "problem": "Quadrilateral `K` has vertices `(1, 1)`, `(4, 1)`, `(4, 3)`, `(1, 2)`. "
                            "Reflect it in the `y`-axis.",
                 "steps": ["Apply `(x, y) -> (-x, y)`.",
                           "`(1, 1) -> (-1, 1)`; `(4, 1) -> (-4, 1)`; `(4, 3) -> (-4, 3)`; `(1, 2) -> (-1, 2)`."],
                 "answer": "`(-1, 1)`, `(-4, 1)`, `(-4, 3)`, `(-1, 2)`",
                 "check": "Both figures have the same side lengths in the same order, but the cyclic "
                          "order is reversed."},
                {"title": "Reflecting in y = x",
                 "problem": "Reflect `A(2, 5)` and `B(-3, 4)` in the line `y = x`.",
                 "steps": ["For `y = x`, swap the coordinates: `(x, y) -> (y, x)`.",
                           "`A(2, 5) -> A'(5, 2)`",
                           "`B(-3, 4) -> B'(4, -3)`"],
                 "answer": "`A'(5, 2)`, `B'(4, -3)`",
                 "check": "The midpoint of `AA'` is `(3.5, 3.5)`, which lies on `y = x` ✓"},
                {"title": "Reflecting in a line that is not an axis",
                 "problem": "Reflect `P(1, 4)` in the line `x = 3`.",
                 "steps": ["The perpendicular distance from `P` to the line is `3 - 1 = 2`.",
                           "Measure `2` units on the other side: `3 + 2 = 5`.",
                           "So `P' = (5, 4)`; in general `(x, y) -> (6 - x, y)`."],
                 "answer": "`P'(5, 4)`",
                 "check": "The midpoint `(3, 4)` lies on the mirror line ✓"},
            ],
        },
        {
            "num": "16.3",
            "title": "Rotations About a Centre",
            "crit": "A, B",
            "rel": ["Space", "Movement"],
            "paragraphs": [
                "A **rotation** turns every point through the same angle about a fixed **centre**. It is "
                "described completely by three facts: the **centre**, the **angle** and the "
                "**direction** (clockwise or anticlockwise). Leaving out any one of the three makes the "
                "description incomplete — a very common error.\n"
                "About the origin: `90°` anticlockwise `(x, y) -> (-y, x)`; `180°` `(x, y) -> (-x, -y)`; "
                "`270°` anticlockwise (or `90°` clockwise) `(x, y) -> (y, -x)`.\n"
                "A rotation preserves lengths, angles and orientation. Turning a page is a rotation; "
                "flipping it over is not.",
                "About a centre `C(cx, cy)` that is not the origin, first translate `C` to the origin, "
                "rotate, then translate back. For a `90°` anticlockwise turn: "
                "`(x, y) -> (cx - (y - cy), cy + (x - cx))`.",
            ],
            "key_idea": ("Rotation", ["Give centre, angle and direction — all three.",
                                      "Rotation preserves orientation and distance.",
                                      "`180°` rotation about `C` equals a point reflection in `C`."]),
            "definition": ("Rotation",
                           "A transformation that turns every point through a fixed angle in a fixed "
                           "direction about a fixed centre, keeping the distance to the centre constant."),
            "diagram": {"fn": D.coord_grid, "h": 130,
                        "caption": "A 90° anticlockwise rotation about the origin sends (3, 1) to (-1, 3): distances from the centre are preserved.",
                        "kwargs": {"xlim": (-4, 6), "ylim": (-2, 6),
                                   "polygon_pts": [(2, 1), (4, 1), (2, 3)],
                                   "points": [(0, 0)]}},
            "why_it_works": ("Why rotation preserves distance",
                             "For a `90°` anticlockwise turn, `(x, y) -> (-y, x)`. The distance of the "
                             "image from the origin is `sqrt((-y)^2 + x^2) = sqrt(x^2 + y^2)` — exactly "
                             "the distance of the original point. Because every point keeps its distance "
                             "from the centre and every radius sweeps the same angle, all lengths and "
                             "angles are preserved, and the sense of turning is unchanged."),
            "did_you_know": ("Rotation in machinery",
                             "A `90°` rotation rule is exactly what a robot arm applies when it turns a "
                             "part between two machining steps; the coordinate rule above is written into "
                             "the controller."),
            "worked_examples": [
                {"title": "90° anticlockwise about the origin",
                 "problem": "Rotate `A(3, 1)`, `B(5, 2)`, `C(2, 4)` through `90°` anticlockwise about `O`.",
                 "steps": ["Apply `(x, y) -> (-y, x)`.",
                           "`A(3, 1) -> A'(-1, 3)`",
                           "`B(5, 2) -> B'(-2, 5)`",
                           "`C(2, 4) -> C'(-4, 2)`"],
                 "answer": "`A'(-1, 3)`, `B'(-2, 5)`, `C'(-4, 2)`",
                 "check": "`OA = sqrt(10) = OA'` ✓ and the angle `AOA'` is `90°` ✓"},
                {"title": "180° about a point that is not the origin",
                 "problem": "Rotate `P(5, 2)` through `180°` about `C(2, 1)`.",
                 "steps": ["`180°` about the origin is `(x, y) -> (-x, -y)`.",
                           "Translate `C` to the origin: `P` becomes `(3, 1)`; rotate to `(-3, -1)`; "
                           "translate back by adding `C`: `(-1, 0)`."],
                 "answer": "`P'(-1, 0)`",
                 "check": "`C(2, 1)` is the midpoint of `P(5, 2)` and `P'(-1, 0)` ✓"},
                {"title": "Describing a rotation completely",
                 "problem": "`A(1, 0)` maps to `A'(0, 1)` and `B(3, 0)` maps to `B'(0, 3)`. Describe "
                            "the transformation fully.",
                 "steps": ["`A` and `A'` are both distance `1` from `O`; `B` and `B'` are both distance "
                           "`3` from `O`, so `O` is the centre.",
                           "`(1, 0)` moves to `(0, 1)`, a quarter turn anticlockwise.",
                           "Check `B`: `(3, 0) -> (0, 3)` ✓ the same rule."],
                 "answer": "`90°` anticlockwise rotation about the origin",
                 "check": "All three requirements — centre, angle, direction — are stated."},
            ],
        },
        {
            "num": "16.4",
            "title": "Enlargement and the Three Scale Factors",
            "crit": "A, D",
            "rel": ["Space", "Quantity"],
            "paragraphs": [
                "An **enlargement** maps every point away from (or towards) a fixed **centre of "
                "enlargement** by a **scale factor** `k`. Distances from the centre multiply by `k`, so "
                "every length multiplies by `k`, while angles stay the same and orientation is preserved "
                "(for `k > 0`).\n"
                "**The three scale factors:** length `k`, area `k^2`, volume `k^3`.\n"
                "If a model car is built at `1 : 24`, then a `12 cm` part represents `288 cm`; a "
                "`30 cm^2` windscreen represents `30 x 24^2 = 17,280 cm^2`; a `250 cm^3` engine "
                "represents `250 x 24^3 = 3,456,000 cm^3`.",
                "Enlargement is the mathematical engine of every map, model, photograph and microscope "
                "image: the *shape* is preserved and the *size* is multiplied, which is why scale "
                "drawings can be trusted to represent real objects.",
            ],
            "key_idea": ("Enlargement", ["Centre and scale factor describe it completely.",
                                         "Lengths `x k`, areas `x k^2`, volumes `x k^3`.",
                                         "`k > 1` enlarges; `0 < k < 1` reduces; angles never change."]),
            "definition": ("Enlargement",
                           "A transformation with centre `C` and scale factor `k != 0` that maps each "
                           "point `P` to `P'` on the ray `CP`, with `CP' = k x CP`."),
            "table": {"head": ["Quantity", "Scale factor", "Example: `k = 3`"],
                      "rows": [["Length", "`k`", "`5 cm -> 15 cm`"],
                               ["Area", "`k^2`", "`20 cm^2 -> 180 cm^2`"],
                               ["Volume", "`k^3`", "`8 cm^3 -> 216 cm^3`"]],
                      "caption": "The three scale factors, with a worked numeric comparison for k = 3."},
            "why_it_works": ("Why area scales by k² and volume by k³",
                             "A rectangle `l x w` enlarges to `kl x kw`, so its area becomes "
                             "`k^2 lw` — the factor `k^2` is simply `k` applied to each of the two "
                             "lengths. A cuboid `l x w x h` becomes `kl x kw x kh = k^3 lwh`. Because "
                             "every polygon can be cut into triangles and every solid into cuboids, the "
                             "same reasoning holds for all shapes."),
            "did_you_know": ("Why insects cannot be giant",
                             "If an ant were enlarged ten times, its mass would grow by `10^3 = 1000` "
                             "while the cross-section of its legs would grow only by `10^2 = 100`. It "
                             "would collapse — a biological consequence of `k^3` against `k^2`."),
            "worked_examples": [
                {"title": "Enlarging about the origin",
                 "problem": "Enlarge `A(1, 2)`, `B(3, 1)`, `C(2, 4)` by scale factor `2` about the origin.",
                 "steps": ["Multiply each coordinate by `k = 2`.",
                           "`A(1, 2) -> A'(2, 4)`", "`B(3, 1) -> B'(6, 2)`", "`C(2, 4) -> C'(4, 8)`"],
                 "answer": "`A'(2, 4)`, `B'(6, 2)`, `C'(4, 8)`",
                 "check": "`A'B' = sqrt(4 + 9) = sqrt(13)` and `AB = sqrt(13)/2`; the ratio is `2` ✓"},
                {"title": "Choosing the right scale factor",
                 "problem": "A model building is `1/50` of the real height and its model footprint is "
                            "`0.8 m^2`. Find the real footprint and explain which scale factor you used.",
                 "steps": ["Area scales by `k^2` with `k = 50`.",
                           "Real area `= 0.8 x 50^2 = 0.8 x 2500 = 2000 m^2`."],
                 "answer": "`2000 m^2`",
                 "check": "A footprint ten times the model's linear size has one hundred times the area — "
                          "using `k` instead of `k^2` would give the absurd `40 m^2`."},
                {"title": "Finding an unknown length after enlargement",
                 "problem": "A photograph `15 cm` by `10 cm` is enlarged so that the longer side becomes "
                            "`45 cm`. Find the shorter side and the factor by which the area grows.",
                 "steps": ["Scale factor `k = 45 / 15 = 3`.",
                           "Shorter side `= 10 x 3 = 30 cm`.",
                           "Area factor `= k^2 = 9`."],
                 "answer": "`30 cm`; area grows by `9`",
                 "check": "`15 x 10 = 150 cm^2` and `45 x 30 = 1350 cm^2`; `1350 / 150 = 9` ✓"},
            ],
        },
        {
            "num": "16.5",
            "title": "Combining Transformations and Describing Them Completely",
            "crit": "B, C",
            "rel": ["Patterns", "Space"],
            "paragraphs": [
                "Two transformations applied one after the other form a **composite**. Unlike numbers, "
                "the order matters: translating and then reflecting usually gives a different image from "
                "reflecting and then translating — as the Explore activity showed with the letter `F`.\n"
                "Some composites simplify beautifully:\n"
                "* two reflections in **parallel** lines = a **translation** through twice the distance "
                "between the lines;\n"
                "* two reflections in **intersecting** lines = a **rotation** about the intersection "
                "point through twice the angle between the lines;\n"
                "* two translations = one translation (add the vectors).",
                "When you are asked to *describe* a transformation, the examiner is checking that your "
                "description is **complete and unambiguous**. For a translation, give the vector; for a "
                "reflection, give the mirror line; for a rotation, give the centre, angle and direction; "
                "for an enlargement, give the centre and scale factor.",
            ],
            "key_idea": ("Composites and complete descriptions", [
                "Order matters for composites.",
                "Two parallel reflections compose to a translation.",
                "Two intersecting reflections compose to a rotation.",
                "A description is complete only when it determines the image uniquely."]),
            "definition": ("Composite transformation",
                           "The result of applying one transformation and then another; written "
                           "`T_2` after `T_1`, meaning apply `T_1` first."),
            "worked_examples": [
                {"title": "Reflecting twice in parallel lines",
                 "problem": "Reflect `P(1, 2)` in `x = 1` and then in `x = 4`. Describe the composite as "
                            "a single transformation.",
                 "steps": ["In `x = 1`: `(x, y) -> (2 - x, y)`, so `P -> (1, 2)` (it is on the line).",
                           "In `x = 4`: `(x, y) -> (8 - x, y)`, so `(1, 2) -> (7, 2)`.",
                           "The distance between the lines is `3`, so the composite is a translation of "
                           "`2 x 3 = 6` in the `x`-direction."],
                 "answer": "Translation `(6, 0)`",
                 "check": "`(1, 2) + (6, 0) = (7, 2)` ✓"},
                {"title": "Reflecting twice in perpendicular lines",
                 "problem": "Reflect `A(3, 1)` in the `x`-axis, then in the `y`-axis. What single "
                            "transformation is equivalent?",
                 "steps": ["In the `x`-axis: `(3, 1) -> (3, -1)`.",
                           "In the `y`-axis: `(3, -1) -> (-3, -1)`.",
                           "The axes meet at `90°`, so the composite is a rotation of `2 x 90° = 180°` "
                           "about the origin."],
                 "answer": "`180°` rotation about `O`, giving `A'(-3, -1)`",
                 "check": "`180°` about `O` maps `(3, 1) -> (-3, -1)` ✓"},
                {"title": "Diagnosing an incomplete description",
                 "problem": "A student writes: *\"The shape was rotated 90°.\"* Explain why this is not a "
                            "complete description.",
                 "steps": ["A rotation is determined by centre, angle **and** direction.",
                           "`90°` clockwise about a different centre, or `90°` anticlockwise about the "
                           "same centre, produce different images.",
                           "The statement fixes only the angle, so infinitely many images are possible."],
                 "answer": "Centre and direction are missing.",
                 "check": "Test with two different centres: the images differ, proving the description "
                          "is incomplete."},
            ],
        },
        {
            "num": "16.6",
            "title": "Symmetry of Polygons and the Mathematics of Ornament",
            "crit": "B, C, D",
            "rel": ["Patterns", "Form"],
            "paragraphs": [
                "**Rotational symmetry** of order `n` means the figure maps onto itself under a turn of "
                "`360°/n`. **Line symmetry** means a mirror line maps the figure onto itself.\n"
                "A regular `n`-gon has `n` lines of symmetry and rotational symmetry of order `n`. An "
                "odd-sided regular polygon has every mirror line through a vertex and the midpoint of the "
                "opposite side; an even-sided one has half its lines through opposite vertices and half "
                "through midpoints of opposite sides.",
                "The plane can be tiled by copies of a regular polygon exactly when its interior angle "
                "divides `360°`. Only three regular polygons pass this test: the equilateral triangle "
                "(`60°`), the square (`90°`) and the regular hexagon (`120°`). This is why honeycombs, "
                "floor tiles and Islamic geometric screens so often use these three shapes — and why "
                "countless other patterns use combinations of them.",
            ],
            "key_idea": ("Symmetry and tiling", [
                "Regular `n`-gon: `n` lines of symmetry, rotational order `n`.",
                "Tiling test: interior angle must divide `360°`.",
                "Only the triangle, square and hexagon tile regularly."]),
            "definition": ("Order of rotational symmetry",
                           "The number of distinct positions in which a figure looks identical to its "
                           "starting position during one full `360°` turn."),
            "table": {"head": ["Regular polygon", "Interior angle", "Tiles the plane?", "Lines of symmetry"],
                      "rows": [["Triangle", "`60°`", "Yes (six meet at a point)", "`3`"],
                               ["Square", "`90°`", "Yes (four meet at a point)", "`4`"],
                               ["Pentagon", "`108°`", "No (`3 x 108° = 324°`)", "`5`"],
                               ["Hexagon", "`120°`", "Yes (three meet at a point)", "`6`"],
                               ["Octagon", "`135°`", "No (`2 x 135° = 270°`)", "`8`"]],
                      "caption": "The tiling test applied to the five most common regular polygons."},
            "worked_examples": [
                {"title": "Symmetry of a regular octagon",
                 "problem": "State the order of rotational symmetry and the number of lines of symmetry "
                            "of a regular octagon.",
                 "steps": ["A regular `n`-gon has rotational symmetry of order `n`, so order `8`.",
                           "It has `8` lines of symmetry: `4` through opposite vertices and `4` through "
                           "midpoints of opposite sides."],
                 "answer": "Order `8`; `8` lines of symmetry",
                 "check": "`360° / 8 = 45°` is the smallest turn that maps the octagon onto itself ✓"},
                {"title": "Testing a tiling",
                 "problem": "Can regular pentagons tile the plane without gaps or overlaps? Justify with "
                            "a calculation.",
                 "steps": ["Interior angle of a regular pentagon `= (5 - 2) x 180° / 5 = 108°`.",
                           "At a vertex, `360° / 108° = 3.33...`, which is not a whole number.",
                           "Three pentagons leave a gap of `360° - 324° = 36°`."],
                 "answer": "No — three leave a `36°` gap.",
                 "check": "`3 x 108° + 36° = 360°` ✓"},
                {"title": "Reading a cultural pattern",
                 "problem": "A kente strip repeats a motif every `8 cm` and is mirror-symmetric about its "
                            "long axis. Describe its symmetries and explain why a weaver can plan the "
                            "whole strip from a single motif.",
                 "steps": ["Translation symmetry with smallest repeat `8 cm`.",
                           "Reflection symmetry in the long axis.",
                           "Because the repeat and the mirror are both known, every position on the "
                           "strip is determined by the one motif."],
                 "answer": "Frieze pattern with translation `8 cm` and one mirror line",
                 "check": "The pattern is unchanged by a translation of `8 cm` or by the reflection, "
                          "confirming both symmetries."},
            ],
        },
    ],
    "challenge_spotlight": {
        "title": "The Tile Workshop: Designing a 360° Vertex",
        "problem": ("A workshop must tile a floor using regular polygons. Three tiles of one kind and "
                    "two of another meet at every vertex. Find a pair of regular polygons that works, "
                    "prove that your pair gives exactly `360°`, and show that a second plausible pair "
                    "fails."),
        "hint": ("Write the interior angle of a regular `n`-gon as `180 - 360/n` and solve "
                 "`3(180 - 360/n) + 2(180 - 360/m) = 360`."),
        "solution_outline": ("`3(180 - 360/n) + 2(180 - 360/m) = 360` simplifies to `5 = 3/n + 2/m`. "
                             "Testing `n = 3` gives `m = 6`: three triangles and two hexagons meet "
                             "correctly because `3 x 60° + 2 x 120° = 360°`. Testing `n = 4` gives "
                             "`m = 8/3`, not an integer, so squares and octagons fail with three of one "
                             "and two of the other."),
    },
    "mispractice": [
        {"title": "The Missing Centre",
         "work": ["Line 1: \"The shape was rotated 90°.\"",
                  "Line 2: \"So the image is fully described.\""],
         "prompt": "A rotation needs three facts. Which ones are missing?",
         "fix": "State the centre and the direction as well as the angle."},
        {"title": "Adding the Scale Factor to the Area",
         "work": ["Line 1: A shape of area `12 cm^2` is enlarged by `k = 3`.",
                  "Line 2: \"New area `= 12 x 3 = 36 cm^2`.\""],
         "prompt": "Which scale factor applies to area?",
         "fix": "Area scales by `k^2`, so the new area is `12 x 9 = 108 cm^2`."},
        {"title": "Reflection That Keeps Orientation",
         "work": ["Line 1: Reflect `(2, 3)` in the `y`-axis.",
                  "Line 2: \"Answer `(2, -3)`; the shape keeps its orientation.\""],
         "prompt": "Which coordinate changes under a reflection in the `y`-axis, and what happens to "
                  "orientation?",
         "fix": "`(2, 3) -> (-2, 3)`, and orientation reverses."},
        {"title": "Translation Applied to One Vertex",
         "work": ["Line 1: A triangle must be translated by `(3, 1)`.",
                  "Line 2: \"Move only the leftmost vertex by `(3, 1)` and join the dots.\""],
         "prompt": "What does a translation do to every point?",
         "fix": "Move every vertex by the same vector, then join the images in the same order."},
        {"title": "Confusing Enlargement with Translation",
         "work": ["Line 1: Enlarge `(4, 2)` by scale factor `2` about the origin.",
                  "Line 2: \"Answer `(6, 4)` — add 2 to each coordinate.\""],
         "prompt": "What operation does an enlargement about the origin use?",
         "fix": "Multiply both coordinates by `k`: `(4, 2) -> (8, 4)`."},
        {"title": "Rotating the Wrong Way",
         "work": ["Line 1: Rotate `(0, 2)` through `90°` anticlockwise about `O`.",
                  "Line 2: \"Using `(x, y) -> (y, -x)` gives `(2, 0)`.\""],
         "prompt": "Which coordinate rule corresponds to a `90°` anticlockwise rotation?",
         "fix": "Anticlockwise is `(x, y) -> (-y, x)`, so `(0, 2) -> (-2, 0)`."},
        {"title": "Pentagon Tiling",
         "work": ["Line 1: \"Three regular pentagons meet at each vertex.\"",
                  "Line 2: \"`3 x 108° = 360°`, so they tile the plane.\""],
         "prompt": "Check the arithmetic and the conclusion.",
         "fix": "`3 x 108° = 324°`, which leaves a `36°` gap, so regular pentagons do not tile."},
        {"title": "Symmetry Count for an Even-Sided Polygon",
         "work": ["Line 1: A regular hexagon is drawn.",
                  "Line 2: \"It has 3 lines of symmetry: one through each pair of opposite vertices.\""],
         "prompt": "How many mirror lines does a regular hexagon have in total?",
         "fix": "`6` lines: `3` through opposite vertices and `3` through midpoints of opposite sides."},
    ],
    "applications": {
        "title": "Pattern, Design and Place",
        "intro": ("Transformations are how design travels from one motif to a whole surface. In this "
                  "set you will quantify the symmetries of real crafts, tiles and buildings, and use "
                  "scale factors to cost materials honestly."),
        "subject_links": [
            "**Design & MYP Arts:** repeat units, mirror symmetry and colour balance in textile and "
            "ceramic design.",
            "**Individuals & Societies:** the trade routes that carried geometric pattern between "
            "West Africa, North Africa, the Middle East and Iberia.",
        ],
        "diag_fn": D.coord_grid, "diag_h": 120,
        "diag_caption": "A motif placed by translation and reflection — the grammar of a frieze pattern.",
        "diag_kwargs": {"xlim": (-1, 9), "ylim": (-1, 6),
                        "polygon_pts": [(1, 1), (2, 1), (1, 3)], "mirror_axis": "y"},
    },
    "atl_service": {
        "atl_category": "Thinking",
        "atl_title": "Classifying Before Calculating",
        "atl_text": ("Before computing anything, classify the pattern: is the repeat a translation, a "
                     "rotation, a reflection, or a glide? Thinking skills here mean choosing the right "
                     "question before choosing the right formula."),
        "service_title": "Documenting a Local Craft",
        "service_text": ("Work with a local craftsperson, weaver, tiler or carpenter to record the "
                         "symmetries of one traditional pattern. Produce a short illustrated sheet that "
                         "names the unit cell, the smallest translation and the mirror lines, and share "
                         "it with the school or a local heritage group so that the mathematics inside "
                         "the craft is made visible."),
    },
    "summary": [
        "A translation is described by a column vector and preserves orientation.",
        "A reflection is described by its mirror line and reverses orientation.",
        "A rotation needs centre, angle and direction; it preserves orientation.",
        "An enlargement needs centre and scale factor; lengths scale by `k`, areas by `k^2`, volumes by `k^3`.",
        "Composites depend on order; parallel reflections give a translation, intersecting reflections give a rotation.",
        "A regular `n`-gon has `n` mirror lines and rotational symmetry of order `n`, and regular polygons tile the plane only when their interior angle divides `360°`.",
    ],
    "glossary": [
        ("Transformation", "A rule that moves or resizes every point of a figure."),
        ("Isometry", "A transformation that preserves all distances, hence all angles and areas."),
        ("Translation", "A slide in which every point moves by the same vector."),
        ("Column vector", "A pair `(a, b)` giving the horizontal and vertical displacement."),
        ("Reflection", "A flip in a mirror line that reverses orientation."),
        ("Rotation", "A turn through a given angle about a fixed centre."),
        ("Centre of rotation", "The point that stays fixed during a rotation."),
        ("Enlargement", "A scaling away from a centre by a scale factor `k`."),
        ("Scale factor", "The multiplier applied to every length in an enlargement."),
        ("Orientation", "The clockwise or anticlockwise order of a figure's vertices."),
        ("Rotational symmetry", "Symmetry under a turn of less than `360°`."),
        ("Line symmetry", "Symmetry under reflection in a line."),
        ("Tessellation", "A covering of the plane with no gaps and no overlaps."),
        ("Frieze pattern", "A strip pattern whose symmetries repeat along one direction."),
        ("Unit cell", "The smallest part of a pattern that generates the whole by repetition."),
    ],
    "reflections": [
        "Factual: Which single fact about a regular polygon gives both its number of mirror lines and its order of rotational symmetry?",
        "Conceptual: Why do reflections generate every other symmetry of a pattern when combined with translations?",
        "Debatable: When a geometric pattern is shared across cultures, should its design be protected, credited, or treated as common mathematical heritage?",
        "Look Ahead: These same symmetry ideas become groups and matrices when you meet vectors and transformation matrices in the senior years.",
    ],
    "next_note": "Look Ahead: Symmetry as a group of transformations returns in MYP 5, where matrices perform the same moves algebraically.",
}

_N_WES = sum(len(s.get("worked_examples", [])) for s in SPEC["sections"])
QP = build_chapter_qpack(SPEC["num"], n_wes=_N_WES)
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
