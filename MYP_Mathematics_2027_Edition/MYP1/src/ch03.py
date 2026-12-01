"""MYP 1 Chapter 3: Powers, Roots and Order of Operations."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "powers, roots and order of operations",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 3,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Exponential Form",
        "title": "Powers, Roots and Order of Operations",
        "title_lines": ["Powers, Roots and", "Order of Operations"],
        "lead": "From binary computer memory and cell division to geometric squares, cubes, and unambiguous universal grammar for mathematical expressions.",
        "soi": "Compact exponential forms and shared operational rules capture multiplicative patterns through simplification while preserving exact equivalence in digital computing.",
        "key_concept": "Form",
        "related": ["Simplification", "Patterns", "Equivalence"],
        "global_context": "Scientific and technical innovation",
        "lens": "digital life, virtual environments and the Information Age",
        "concept_link": "Rewriting repeated multiplication in index **form** highlights **patterns** and achieves **simplification** without ever breaking numerical **equivalence**.",
        "gc_link": "Within **Scientific and technical innovation** (*digital life, virtual environments and the Information Age*), powers of two and unambiguous operational order run every processor.",
        "factual": "What do powers, square and cube roots, and the order of operations mean when simplifying numerical expressions?",
        "conceptual": "How do recurring index patterns explain why any non-zero base raised to the power zero maintains equivalence with one?",
        "debatable": "Should digital calculators and programming languages enforce one universal order of operations, or require brackets for every calculation?",
        "objectives": [
            "Evaluate squares, cubes, higher integer powers, square roots, and cube roots accurately.",
            "Discover, justify, and apply the index laws `a^m \u00d7 a^n = a^{m+n}`, `a^m \u00f7 a^n = a^{m-n}`, `(a^m)^n = a^{mn}`, and `a^0 = 1`.",
            "Bracket non-square roots (`\u221ak`) between consecutive integers using perfect-square benchmarks.",
            "Evaluate multi-step expressions with nested brackets, fraction bars, powers, roots, and signed numbers.",
        ],
        "opener_art": D.opener_ch03,
        "art_caption": "Geometric 3\u00d73 square and 3\u00d73\u00d73 cube arrays alongside exponential doubling growth.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 1\u20132 (Multiplication Fluency & Signed Numbers)",
        "intro": "Check your command of multiplication facts, square areas, and signed products (`(-3)\u00d7(-3)`) before generalising repeated multiplication to index laws.",
        "diag_fn": D.power_visual,
        "diag_h": 58,
        "diag_kwargs": {"n": 3, "show_cube": True},
        "diag_caption": "Visualising 3^2 = 9 unit squares and 3^3 = 27 unit cubes.",
    },
    "explore": {
        "title": "Paper-Folding Layers & Discovering the Laws of Indices",
        "scenario": "Take a crisp sheet of paper (`1` layer `= 2^0`). Fold it in half once (`2` layers), twice (`4` layers), three times (`8` layers), and tabulate `2^n`.",
        "diag_fn": D.growth_curve,
        "diag_h": 64,
        "diag_kwargs": {"p0": 1, "rate": 1.0, "years": 6, "label": "Layers = 2^n"},
        "diag_caption": "Doubling at every fold produces rapid exponential growth 1, 2, 4, 8, 16, 32, 64.",
        "steps": [
            "Write `2^3 \u00d7 2^2` out in full as `(2\u00d72\u00d72) \u00d7 (2\u00d72)` and count the total factors of `2`.",
            "Write `2^5 \u00f7 2^2` as a fraction `(2\u00d72\u00d72\u00d72\u00d72)/(2\u00d72)` and cancel common factors.",
            "Step backwards along `2^3 = 8 \u2192 2^2 = 4 \u2192 2^1 = 2 \u2192 2^0 = ?` by dividing by `2` each step. What value must `2^0` take?",
            "Test whether the exact same patterns hold for base `3` and base `5`.",
        ],
        "discovery": "When the **base `a` (`a \u2260 0`) is identical**, multiplying adds exponents (`a^m \u00d7 a^n = a^{m+n}`), dividing subtracts exponents (`a^m \u00f7 a^n = a^{m-n}`), and dividing `a^n \u00f7 a^n = 1` forces **`a^0 = 1`**.",
    },
    "sections": [
        {
            "num": "3.1",
            "title": "Index Notation, Squares, Cubes & Higher Powers",
            "crit": "A, C",
            "rel": ["Form", "Representation"],
            "paragraphs": [
                "Just as `5 + 5 + 5 + 5` compresses to `4 \u00d7 5`, the repeated product `5 \u00d7 5 \u00d7 5 \u00d7 5` compresses to **`5^4`**, read *'5 to the power of 4'*, where `5` is the **base** and `4` is the **index** (or **exponent**).",
                "Second powers `n^2` are called **squares** because an `n \u00d7 n` grid has area `n^2` (`1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225`); third powers `n^3` are called **cubes** because an `n \u00d7 n \u00d7 n` block has volume `n^3` (`1, 8, 27, 64, 125, 216, 343, 512, 729, 1000`).",
            ],
            "definition": ("Positive Integer Exponent", "For any real number `a` and positive integer `n`, `a^n = a \u00d7 a \u00d7 \u2026 \u00d7 a` (`n` factors of `a`), with `a^1 = a`."),
            "did_you_know": ("Ren\u00e9 Descartes & Modern Superscript Exponents (1637)", "In *La G\u00e9om\u00e9trie* (1637), French philosopher-mathematician **Ren\u00e9 Descartes** popularised writing `a^3` and `a^4` with raised Hindu\u2013Arabic numerals\u2014the sleek notation we still use worldwide."),
            "worked_examples": [
                {
                    "title": "Evaluating Positive & Signed Integer Powers",
                    "problem": "Calculate:  (a) `2^6`   (b) `5^3 - 4^2`   (c) `(-3)^4` vs `-3^4`.",
                    "steps": [
                        ("Part (a)", "2^6 = 2\u00d72\u00d72\u00d72\u00d72\u00d72 = 64", "Six factors of 2 (NOT 2\u00d76!)"),
                        ("Part (b)", "5^3 - 4^2 = 125 - 16 = 109", "Cube 5 and square 4 first"),
                        ("Part (c)", "(-3)^4 = +81,  whereas  -3^4 = -(3^4) = -81", "Brackets govern whether '-' is raised"),
                    ],
                    "answer": "(a) `64`;  (b) `109`;  (c) `+81` and `-81`",
                },
            ],
        },
        {
            "num": "3.2",
            "title": "The Fundamental Laws of Indices",
            "crit": "A, B, C",
            "rel": ["Patterns", "Simplification"],
            "paragraphs": [
                "When expressions share the **same base**, index laws simplify products, quotients, and powers of powers without expanding huge numbers.",
                "Always check that the bases match (`2^3 \u00d7 3^4` cannot combine into `6^7`!) and that the operation is multiplication or division (`2^3 + 2^4 = 8 + 16 = 24 \u2260 2^7`).",
            ],
            "key_idea": ("Four Core Index Laws (`a \u2260 0`)", [
                "**Product Law:** `a^m \u00d7 a^n = a^{m + n}`",
                "**Quotient Law:** `a^m \u00f7 a^n = a^{m - n}`",
                "**Power of a Power:** `(a^m)^n = a^{m \u00d7 n}`",
                "**Zero-Index Law:** `a^0 = 1`  *(since `a^n \u00f7 a^n = a^{n-n} = a^0` and any non-zero number divided by itself equals `1`)*.",
            ]),
            "worked_examples": [
                {
                    "title": "Combining Index Laws on a Common Base",
                    "problem": "Simplify fully in index form:  (a) `(7^5 \u00d7 7^4) \u00f7 7^3`   (b) `(3^2)^4 \u00f7 3^5 + 9^0`.",
                    "steps": [
                        ("Part (a) add then subtract", "7^{5+4} \u00f7 7^3 = 7^9 \u00f7 7^3 = 7^{9-3} = 7^6", "Same base 7 throughout"),
                        ("Part (b) power of power & zero law", "3^{2\u00d74} \u00f7 3^5 + 1 = 3^8 \u00f7 3^5 + 1 = 3^3 + 1", "And 3^3 + 1 = 28 if evaluated"),
                    ],
                    "answer": "(a) `7^6`;  (b) `3^3 + 1` (`= 28`)",
                },
            ],
        },
        {
            "num": "3.3",
            "title": "Square Roots, Cube Roots & Estimating Irrational Roots",
            "crit": "A, C",
            "rel": ["Equivalence", "Approximation"],
            "paragraphs": [
                "Taking a **root** reverses raising to a power: for `a \u2265 0`, the principal **square root** `\u221aa` is the non-negative number whose square is `a` (`\u221a49 = 7`). The **cube root** `\u221ba` is the unique real number whose cube is `a`, which works for negative numbers too (`\u221b(-27) = -3` because `(-3)^3 = -27`)!",
                "When an integer `N` is **not** a perfect square (such as `N = 40`), `\u221aN` is an unending non-repeating decimal (an *irrational surd*, proved in MYP 3 Chapter 1). We trap `\u221a40` tightly by sandwiching `40` between consecutive perfect squares: `36 < 40 < 49 \u21d2 6 < \u221a40 < 7`.",
            ],
            "worked_examples": [
                {
                    "title": "Exact Roots & Sandwiching Non-Square Roots",
                    "problem": "(a) Evaluate `\u221a144 + \u221b(-64)`.   (b) Find the consecutive integers bounding `\u221a53` and state which integer is closer.",
                    "steps": [
                        ("Part (a)", "\u221a144 = 12  and  \u221b(-64) = -4 \u21d2 12 + (-4) = 8", "(-4)^3 = -64"),
                        ("Sandwich 53 between squares", "49 < 53 < 64 \u21d2 \u221a49 < \u221a53 < \u221a64 \u21d2 7 < \u221a53 < 8", "7^2 = 49, 8^2 = 64"),
                        ("Compare distances", "53 - 49 = 4  vs  64 - 53 = 11 \u21d2 closer to 7", "Actual \u221a53 \u2248 7.28"),
                    ],
                    "answer": "(a) `8`;  (b) `7 < \u221a53 < 8`, closer to `7`",
                    "diag_fn": D.number_line,
                    "diag_h": 52,
                    "diag_kwargs": {"vmin": 6, "vmax": 9, "step": 1, "marks": ((7, "7"), (7.28, "\u221a53"), (8, "8"))},
                },
            ],
        },
        {
            "num": "3.4",
            "title": "Order of Operations (BIDMAS / GEMA) & Implicit Grouping",
            "crit": "A, C",
            "rel": ["Simplification", "Logic"],
            "paragraphs": [
                "So that `3 + 4 \u00d7 5` means the exact same number (`23`) in Tokyo, Porto-Novo, and Geneva, mathematicians follow a universal hierarchy (**GEMA / BIDMAS**):",
                "**1. Grouping symbols** (`( )`, `[ ]`, radical bars `\u221a(...)`, and horizontal fraction bars `(num)/(den)`) \u2192 **2. Exponents & Roots** \u2192 **3. Multiplication & Division** *(equal priority, evaluated strictly **left to right**!)* \u2192 **4. Addition & Subtraction** *(equal priority, evaluated strictly **left to right**!)*.",
            ],
            "why_it_works": (
                "Why Multiplication Precedes Addition & Why `\u00f7` and `\u00d7` Have Equal Priority",
                "Multiplication is shorthand for repeated addition: `3 + 4 \u00d7 5 = 3 + (5 + 5 + 5 + 5) = 23`. Meanwhile, division is multiplication by a reciprocal (`24 \u00f7 4 \u00d7 3 = 24 \u00d7 (1/4) \u00d7 3 = 18`), so `\u00f7` and `\u00d7` sit on the **same tier** left-to-right.",
            ),
            "worked_examples": [
                {
                    "title": "Equal-Priority Left-to-Right Trap",
                    "problem": "Evaluate `36 \u00f7 6 \u00d7 3 - 10 + 4`.",
                    "steps": [
                        ("Left-to-right on \u00f7 and \u00d7", "(36 \u00f7 6) \u00d7 3 = 6 \u00d7 3 = 18", "Do NOT compute 6\u00d73 first!"),
                        ("Left-to-right on - and +", "(18 - 10) + 4 = 8 + 4 = 12", "Do NOT compute 10+4 first!"),
                    ],
                    "answer": "`12`",
                },
                {
                    "title": "Nested Brackets, Roots & Fraction Bars",
                    "problem": "Evaluate `(5^2 + \u221a(9 + 16)) / (2^3 - 3)`.",
                    "steps": [
                        ("Simplify inside radical & power", "\u221a(9 + 16) = \u221a25 = 5;   5^2 = 25", "Radical acts as brackets"),
                        ("Evaluate numerator & denominator", "Numerator = 25 + 5 = 30;   Denominator = 8 - 3 = 5", "Fraction bar groups top & bottom"),
                        ("Divide", "30 \u00f7 5 = 6", "Final step"),
                    ],
                    "answer": "`6`",
                },
                {
                    "title": "Inserting Brackets to Hit a Target Value",
                    "problem": "Insert one pair of brackets into `4 + 3 \u00d7 5^2 - 18` so that the expression equals `157`.",
                    "steps": [
                        ("Check unbracketed value", "4 + 3 \u00d7 25 - 18 = 4 + 75 - 18 = 61", "Too small"),
                        ("Group (4 + 3) before multiplying by 25", "(4 + 3) \u00d7 5^2 - 18 = 7 \u00d7 25 - 18 = 175 - 18 = 157", "Matches target!"),
                    ],
                    "answer": "`(4 + 3) \u00d7 5^2 - 18 = 157`",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Why `\u221a(a^2 + b^2)` Is Almost Never Equal to `a + b`",
        "Test `a = 3, b = 4`: `\u221a(3^2 + 4^2) = \u221a(9 + 16) = \u221a25 = 5`, whereas `3 + 4 = 7`! Square roots distribute over **multiplication** (`\u221a(ab) = \u221aa \u00b7 \u221ab`), NEVER over addition.",
    ),
    "mispractice": [
        {"title": "Multiplying Base by Exponent (`2^5 = 10`)", "work": ["Calculate 2^5:", "2 \u00d7 5 = 10."], "fix": "Line 2 error: `2^5 = 2\u00d72\u00d72\u00d72\u00d72 = 32`, not `2\u00d75`."},
        {"title": "Multiplying Bases in the Product Law (`3^2 \u00d7 3^4 = 9^6`)", "work": ["Simplify 3^2 \u00d7 3^4:", "(3\u00d73)^{2+4} = 9^6."], "fix": "Line 2 error: keep the common base `3` unchanged and add exponents \u2192 `3^6`."},
        {"title": "Adding Exponents Across Addition (`2^3 + 2^4 = 2^7`)", "work": ["Evaluate 2^3 + 2^4:", "2^{3+4} = 2^7 = 128."], "fix": "Line 2 error: index laws apply to `\u00d7` and `\u00f7`, not `+`! `8 + 16 = 24`."},
        {"title": "Writing `a^0 = 0`", "work": ["Evaluate 15^0 + 4^2:", "0 + 16 = 16."], "fix": "Line 2 error: `15^0 = 1` (for any non-zero base), so `1 + 16 = 17`."},
        {"title": "Adding Exponents in Power-of-a-Power `(5^2)^3`", "work": ["Simplify (5^2)^3:", "5^{2+3} = 5^5."], "fix": "Line 2 error: `(5^2)^3 = 5^2 \u00d7 5^2 \u00d7 5^2 = 5^{2\u00d73} = 5^6`."},
        {"title": "'Multiply Before Divide' Myth in BIDMAS", "work": ["Calculate 24 \u00f7 4 \u00d7 2:", "24 \u00f7 8 = 3."], "fix": "Line 2 error: `\u00f7` and `\u00d7` share equal priority left-to-right: `(24 \u00f7 4) \u00d7 2 = 6 \u00d7 2 = 12`."},
        {"title": "Splitting a Square Root Over Addition", "work": ["Evaluate \u221a(36 + 64):", "\u221a36 + \u221a64 = 6 + 8 = 14."], "fix": "Line 2 error: add inside the radical grouping bar first: `\u221a100 = 10`."},
        {"title": "Adding Before Squaring", "work": ["Evaluate 3 + 2 \u00d7 4^2:", "5 \u00d7 16 = 80."], "fix": "Line 2 error: exponents then multiplication precede addition: `3 + 2\u00d716 = 3 + 32 = 35`."},
    ],
    "applications": {
        "title": "Binary Data Storage, Microbiology Doubling & Structural Scaling",
        "intro": "Digital computers store data in powers of `2` (`2^{10} = 1,024` bytes), bacterial populations double exponentially, and architects link side lengths to square floor areas and cubic storage volumes via powers and roots.",
        "diag_fn": D.power_visual,
        "diag_h": 58,
        "diag_kwargs": {"n": 4, "show_cube": True},
        "diag_caption": "Scaling edge length to n = 4 gives surface face area 4^2 = 16 and volume 4^3 = 64.",
        "subject_links": [
            "**Digital Design & Computer Science:** Binary bits (`2^8 = 256` colour levels, `2^{10} = 1,024`).",
            "**Sciences (Biology & Physics):** Mitosis cell doubling (`N_0 \u00b7 2^t`) and inverse-square light intensity (`1/d^2`).",
            "**Arts & Architecture:** Modular cubic pavilions and square-grid proportions.",
        ],
    },
    "atl_service": {
        "atl_category": "Thinking & Self-Management Skills",
        "atl_title": "One Operational Tier Per Written Line",
        "atl_text": "When simplifying a complex expression, underline the highest-priority operation on each line and copy every untouched part verbatim directly underneath. Funnel-shaped vertical working makes errors virtually impossible to hide.",
        "service_title": "Digital Literacy Poster: Why Passwords Need Exponential Search Spaces",
        "service_text": "Create an interactive school cybersecurity display showing why an `8`-character password drawn from `62` characters (`62^8 \u2248 2.18 \u00d7 10^{14}`) is vastly safer than a `4`-digit PIN (`10^4 = 10,000`), helping classmates protect their digital accounts.",
    },
    "close": {
        "summary": [
            "`a^n` denotes `n` factors of `a`; `n^2` models square area and `n^3` models cubic volume.",
            "For common base `a \u2260 0`: `a^m \u00d7 a^n = a^{m+n}`, `a^m \u00f7 a^n = a^{m-n}`, `(a^m)^n = a^{mn}`, and `a^0 = 1`.",
            "`\u221aa` (`a \u2265 0`) and `\u221ba` invert squaring and cubing; sandwich non-square `\u221aN` between consecutive squares.",
            "Operational hierarchy: **Grouping** (`()`, `\u221a`, fraction bar) \u2192 **Exponents/Roots** \u2192 **`\u00d7` and `\u00f7` left-to-right** \u2192 **`+` and `-` left-to-right**.",
        ],
        "glossary": [
            ["Base", "The repeated factor `a` in a power `a^n`."],
            ["Index / Exponent", "The superscript `n` in `a^n` indicating how many factors of `a` are multiplied."],
            ["Perfect square", "An integer of the form `n^2` (`1, 4, 9, 16, 25, \u2026`)."],
            ["Perfect cube", "An integer of the form `n^3` (`1, 8, 27, 64, 125, \u2026` and `-1, -8, -27, \u2026`)."],
            ["Square root (`\u221aa`)", "The non-negative number whose square equals `a`."],
            ["Cube root (`\u221ba`)", "The unique real number whose cube equals `a`."],
            ["Index laws", "Algebraic identities simplifying powers that share the same base."],
            ["Implicit grouping", "Grouping created automatically by a radical bar or a horizontal fraction bar."],
        ],
        "reflections": [
            "**Factual:** Why does `24 \u00f7 6 \u00d7 2` equal `8` rather than `2`?",
            "**Conceptual:** How does stepping down `a^3, a^2, a^1, a^0` by dividing by `a` already hint at what `a^{-1}` will mean in MYP 2 and MYP 3?",
            "**Debatable:** Should calculators reject ambiguous flat expressions like `8 \u00f7 2(2 + 2)` unless explicit brackets are typed?",
        ],
        "next_note": "In **Chapter 4 (*Factors, Multiples and Prime Factorisation*)**, we use exponents to break every integer larger than `1` into its unique atomic prime-power DNA.",
    },
}

_QPACK = build_chapter_qpack(3)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
