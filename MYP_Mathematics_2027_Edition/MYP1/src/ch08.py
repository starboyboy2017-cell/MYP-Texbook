"""MYP 1 Chapter 8: Algebraic Expressions, Equations and Formulae."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "algebraic expressions, linear equations and formulae",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 8,
        "branch": "Algebra",
        "kicker": "Branch \u00b7 Algebra \u00b7 Symbolic Balance",
        "title": "Algebraic Expressions, Equations and Formulae",
        "title_lines": ["Algebraic Expressions,", "Equations and Formulae"],
        "lead": "From Al-Khwarizmi's art of *al-jabr* ('restoration and balancing') to modern scientific formulae, letters represent generalised numbers obeying every law of arithmetic.",
        "soi": "By simplifying symbolic forms while maintaining balance and equivalence, algebraic models turn everyday puzzles into clear practical solutions.",
        "key_concept": "Form",
        "related": ["Equivalence", "Simplification", "Models"],
        "global_context": "Scientific and technical innovation",
        "lens": "systems, models, methods; products, processes and solutions",
        "concept_link": "Collecting like terms and balancing equations reshape algebraic **form** through **simplification** and **equivalence** so **models** stay true for every valid input.",
        "gc_link": "Anchored in **Scientific and technical innovation** (*systems, models, methods; products, processes and solutions*), formulae power repeatable design calculations.",
        "factual": "What distinguishes an expression, an equation, and a formula, and how do inverse operations isolate an unknown?",
        "conceptual": "Why can like algebraic terms be combined through simplification while unlike powers must remain separate to preserve equivalence?",
        "debatable": "Did inventing concise symbolic form advance engineering solutions more than inventing physical measuring instruments?",
        "objectives": [
            "Write algebraic expressions using standard conventions, identify terms/coefficients/constants, and substitute directed values accurately.",
            "Simplify expressions by collecting like terms and expanding single brackets via the distributive law `a(b + c) = ab + ac`.",
            "Construct and solve one-step and two-step linear equations (including brackets and fractional forms) using balance equivalence.",
            "Translate word/geometric problems into equations and substitute into multi-variable scientific and geometric formulae.",
        ],
        "opener_art": D.opener_ch08,
        "art_caption": "Equilibrium balance pan modelling 2x + 3 = 11 alongside a rectangular distributive area model.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 2, 3 & 7 (Signed BIDMAS & Function Machines)",
        "intro": "Refresh signed multiplication (`-3 \u00d7 (-4) = +12`), order of operations, and reversing two-step function machines.",
        "diag_fn": D.balance_scale,
        "diag_h": 58,
        "diag_caption": "Whatever operation is performed on the left pan must be mirrored identically on the right pan.",
    },
    "explore": {
        "title": "Mystery Pouches on an Apothecary Balance Scale",
        "scenario": "On the left pan sit `3` identical sealed pouches (each holding `x` gold beans) plus `4` loose beans; on the right pan sit `19` loose beans, and the beam is perfectly horizontal.",
        "diag_fn": D.balance_scale,
        "diag_h": 62,
        "diag_kwargs": {"left_lbl": "3x + 4", "right_lbl": "19"},
        "diag_caption": "Removing 4 loose beans from both pans preserves horizontal balance: 3x = 15.",
        "steps": [
            "Write the equilibrium condition as an algebraic equation.",
            "Remove `4` loose beans from **both** pans. What simpler equation describes the remaining balance?",
            "Divide the contents of both pans into `3` equal groups to reveal `x`.",
            "Check your answer by counting total beans on the left when each pouch holds `x` beans.",
        ],
        "discovery": "An **equation** is a statement of balance (`LHS = RHS`). Applying the **exact same inverse operation** to both sides generates a chain of simpler **equivalent equations** culminating in `x = 5`.",
    },
    "sections": [
        {
            "num": "8.1",
            "title": "Algebraic Conventions, Vocabulary & Signed Substitution",
            "crit": "A, C",
            "rel": ["Form", "Representation"],
            "paragraphs": [
                "In algebra, multiplication signs are suppressed and numbers precede alphabetical letters: `4 \u00d7 b \u00d7 a = 4ab`, `1 \u00d7 x = x`, `x \u00d7 x = x^2`, and division is written as a fraction `x \u00f7 5 = x/5`.",
                "In the **expression** `5x^2 - 3x + 7`, the parts `5x^2`, `-3x`, and `+7` are **terms**; `5` and `-3` (including the sign!) are **coefficients**; and `+7` is the **constant term**. Distinguishing four core structures is vital:\n\u2022 **Expression:** `3x + 2` *(no `=` sign; can be simplified or evaluated)*.\n\u2022 **Equation:** `3x + 2 = 14` *(true for specific unknown value(s), here `x = 4`)*.\n\u2022 **Identity:** `3(x + 2) \u2261 3x + 6` *(true for **every** value of `x`)*.\n\u2022 **Formula:** `A = (1/2)bh` *(relates two or more measurable variables)*.",
            ],
            "did_you_know": ("Muhammad ibn Musa al-Khwarizmi (c. 780\u2013850 CE)", "Working at Baghdad's *House of Wisdom*, **Al-Khwarizmi** wrote *Al-Kitab al-Mukhtasar fi Hisab al-Jabr wal-Muqabala* (~820 CE). *Al-jabr* ('restoring' subtracted terms to the opposite side) gave the world **algebra**, and his Latinised name gave us **algorithm**!"),
            "worked_examples": [
                {
                    "title": "Translating Phrase to Algebra & Substituting Negatives",
                    "problem": "(a) Write *'5 less than the square of twice `n`'* algebraically.  (b) Evaluate `2a^2 - 3ab` when `a = -4` and `b = 5`.",
                    "steps": [
                        ("Part (a) build inside-out", "Twice n is 2n; its square is (2n)^2 = 4n^2; 5 less is 4n^2 - 5", "Note (2n)^2 = 4n^2, not 2n^2!"),
                        ("Part (b) bracket negatives", "2(-4)^2 - 3(-4)(5) = 2(16) - (-60)", "(-4)^2 = +16; -3(-4)(5) = +60"),
                        ("Combine", "32 + 60 = 92", "Exact result"),
                    ],
                    "answer": "(a) `(2n)^2 - 5 = 4n^2 - 5`;  (b) `92`",
                },
            ],
        },
        {
            "num": "8.2",
            "title": "Collecting Like Terms & Expanding Single Brackets",
            "crit": "A, C",
            "rel": ["Equivalence", "Simplification"],
            "paragraphs": [
                "**Like terms** have the **exact same variables raised to the exact same powers** (`4xy` and `-7yx` are like terms because `xy = yx`, whereas `4x` and `4x^2` are *unlike*!). By the distributive law in reverse, `4x + 7x = (4 + 7)x = 11x`.",
                "Expanding a single bracket distributes the outside multiplier across **every** term inside: **`a(b + c) = ab + ac`**. Watch negative multipliers closely: `-3(2x - 5) = -6x + 15`!",
            ],
            "why_it_works": (
                "Geometric Area Proof of `a(b + c) = ab + ac`",
                "A rectangle of height `a` and total width `(b + c)` has area `a(b + c)`. Splitting its width into `b` and `c` partitions the rectangle into two sub-rectangles of areas `ab` and `ac`, proving `a(b + c) \u2261 ab + ac`!",
                D.area_brackets,
                "Area model proving 3(x + 4) = 3x + 12.",
                {"top_terms": ("x", "+ 4"), "side_terms": ("3",), "cells": (("3x", "+12"),)},
            ),
            "worked_examples": [
                {
                    "title": "Collecting Like Terms & Expanding Two Brackets",
                    "problem": "Simplify fully:  (a) `5x^2 - 3x + 2x^2 + 8x - 4`   (b) `4(2m + 3) - 3(m - 5)`.",
                    "steps": [
                        ("Part (a) group powers of x", "(5 + 2)x^2 + (-3 + 8)x - 4 = 7x^2 + 5x - 4", "Keep x^2 and x separate!"),
                        ("Part (b) distribute -3 carefully", "8m + 12 - 3m + 15", "-3 \u00d7 (-5) = +15!"),
                        ("Collect like terms", "5m + 27", "Simplified linear form"),
                    ],
                    "answer": "(a) `7x^2 + 5x - 4`;  (b) `5m + 27`",
                },
            ],
        },
        {
            "num": "8.3",
            "title": "Solving Linear Equations by Inverse Balance",
            "crit": "A, C",
            "rel": ["Equivalence", "Logic"],
            "paragraphs": [
                "To solve a linear equation, peel away operations around the unknown in **reverse BIDMAS order**, maintaining `=` alignment down the page. Best of all, algebra is **self-checking**: substituting your root back into the original `LHS` proves certainty!",
            ],
            "worked_examples": [
                {
                    "title": "Two-Step Equations with Negatives & Fractions",
                    "problem": "Solve and check:  (a) `19 - 4x = 3`   (b) `(2x - 5) / 3 = 7`.",
                    "steps": [
                        ("Part (a) subtract 19, divide by -4", "-4x = 3 - 19 = -16 \u21d2 x = (-16)/(-4) = 4", "Check: 19 - 4(4) = 3 \u2713"),
                        ("Part (b) multiply both sides by 3", "2x - 5 = 21 \u21d2 2x = 26 \u21d2 x = 13", "Check: (26 - 5)/3 = 21/3 = 7 \u2713"),
                    ],
                    "answer": "(a) `x = 4`;  (b) `x = 13`",
                },
                {
                    "title": "Equations Containing Brackets",
                    "problem": "Solve `5(x - 2) + 3 = 28`.",
                    "steps": [
                        ("Expand or subtract 3 first", "5(x - 2) = 25", "Subtract 3 from both sides"),
                        ("Divide by 5 then add 2", "x - 2 = 5 \u21d2 x = 7", "Check: 5(5) + 3 = 28 \u2713"),
                    ],
                    "answer": "`x = 7`",
                },
            ],
        },
        {
            "num": "8.4",
            "title": "Constructing Equations & Using Real-World Formulae",
            "crit": "A, C, D",
            "rel": ["Models", "Representation"],
            "paragraphs": [
                "To model a word or geometric problem: (1) **Define your variable** explicitly with units (*'Let `w` cm be the width'*); (2) express all other quantities in terms of `w`; (3) equate two expressions for the given total to form an equation; (4) solve and answer in context!",
            ],
            "worked_examples": [
                {
                    "title": "Forming & Solving a Consecutive-Integer / Perimeter Problem",
                    "problem": "Three consecutive integers sum to `114`. Form an algebraic equation to find all three integers.",
                    "steps": [
                        ("Define smallest integer n", "Integers are n, n + 1, and n + 2", "Consecutive step +1"),
                        ("Form & simplify sum", "n + (n + 1) + (n + 2) = 114 \u21d2 3n + 3 = 114", "Collect like terms"),
                        ("Solve", "3n = 111 \u21d2 n = 37 \u21d2 integers are 37, 38, 39", "Check: 37+38+39 = 114 \u2713"),
                    ],
                    "answer": "`37, 38, 39`",
                },
                {
                    "title": "Substituting & Solving Within a Temperature Formula",
                    "problem": "Fahrenheit `F` and Celsius `C` satisfy `F = (9/5)C + 32`. (a) Find `F` when `C = -15\u00b0C`. (b) Find `C` when `F = 77\u00b0F`.",
                    "steps": [
                        ("Part (a) substitute C = -15", "F = (9/5)(-15) + 32 = -27 + 32 = 5\u00b0F", "Signed product -27"),
                        ("Part (b) set F = 77 & solve", "77 = (9/5)C + 32 \u21d2 45 = (9/5)C \u21d2 C = 45 \u00d7 (5/9) = 25\u00b0C", "Inverse steps"),
                    ],
                    "answer": "(a) `5\u00b0F`;  (b) `25\u00b0C`",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "When Has an Equation Zero Solutions or Infinitely Many?",
        "Try solving `2(x + 3) = 2x + 10` \u2192 `6 = 10` (impossible: **zero solutions**!). Now try `2(x + 3) = 2x + 6` \u2192 `6 = 6` (an **identity**: **every** real `x` is a solution!).",
    ),
    "mispractice": [
        {"title": "Combining Unlike Powers (`3x + 4x^2 = 7x^3`)", "work": ["Simplify 3x + 4x^2:", "7x^3."], "fix": "Line 2 error: `x` and `x^2` are **unlike terms**; `3x + 4x^2` is already in simplest form!"},
        {"title": "Multiplying Only the First Term Inside Brackets", "work": ["Expand 5(2x + 3):", "10x + 3."], "fix": "Line 2 error: distribute `5` to **both** terms \u2192 `10x + 15`."},
        {"title": "Sign Error Distributing a Negative Outside Brackets", "work": ["Expand 10 - 2(x - 4):", "10 - 2x - 8 = 2 - 2x."], "fix": "Line 2 error: `-2 \u00d7 (-4) = +8`, giving `10 - 2x + 8 = 18 - 2x`."},
        {"title": "Writing `x + x = x^2`", "work": ["Simplify x + x + x:", "x^3."], "fix": "Line 2 error: `x + x + x = 3x` (repeated addition); `x \u00d7 x \u00d7 x = x^3` (repeated multiplication)."},
        {"title": "Detaching a Sign From Its Term When Rearranging", "work": ["Simplify 8a - 3b + 2a:", "8a - 2a + 3b = 6a + 3b."], "fix": "Line 2 error: `+` belongs to `+2a` and `-` belongs to `-3b` \u2192 `(8a + 2a) - 3b = 10a - 3b`."},
        {"title": "Multiplying Only One Term When Clearing a Denominator", "work": ["Solve x/4 + 3 = 5:", "Multiply by 4 \u2192 x + 3 = 20 \u21d2 x = 17."], "fix": "Line 2 error: subtract `3` first (`x/4 = 2 \u21d2 x = 8`) or multiply **every** term by `4` (`x + 12 = 20 \u21d2 x = 8`)."},
        {"title": "Confusing `2x^2` with `(2x)^2` During Substitution", "work": ["Evaluate 2x^2 at x = 3:", "(2 \u00d7 3)^2 = 36."], "fix": "Line 2 error: exponent binds only to `x`: `2 \u00d7 (3^2) = 2 \u00d7 9 = 18`."},
        {"title": "Stringing Invalid Running Equals Signs", "work": ["Solve 3x + 4 = 19:", "19 - 4 = 15 \u00f7 3 = 5."], "fix": "Line 2 error: `19 - 4 \u2260 5`! Write separate balanced equations: `3x = 15`, then `x = 5`."},
    ],
    "applications": {
        "title": "Physics Kinematics, Clinical Dosage Rules, Tariffs & Structural Framing",
        "intro": "Every spreadsheet formula (`=B2*C2+Fixed`), electrical law (`V = IR`), thermal equation, and architectural perimeter specification translates verbal constraints into clean symbolic algebra.",
        "diag_fn": D.area_brackets,
        "diag_h": 58,
        "diag_kwargs": {"top_terms": ("w", "+ 3"), "side_terms": ("4",), "cells": (("4w", "+12"),)},
        "diag_caption": "Extending a 4 m solar array by 3 m adds 4 \u00d7 3 = 12 m^2 to the original 4w m^2.",
        "subject_links": [
            "**Sciences:** Ohm's law `V = IR`, density `\u03c1 = m/V`, Hooke's spring law `F = kx`, and `F = ma`.",
            "**Individuals & Societies:** Linear cost/revenue break-even equations.",
            "**Digital Design:** Variables and assignment expressions in Python and spreadsheets.",
        ],
    },
    "atl_service": {
        "atl_category": "Communication & Self-Management Skills",
        "atl_title": "Define Variables First & Substitute Back to Check Every Equation",
        "atl_text": "Never start a word problem with naked algebra: write `'Let x be ...'` on Line 1, keep `=` signs aligned vertically, and spend five seconds substituting your final answer into the original statement to guarantee `100%` accuracy.",
        "service_title": "Automated Fair-Split & Event-Budgeting Spreadsheet for School Clubs",
        "service_text": "Build an open-template budget spreadsheet with locked algebraic formulae (`Total = Fixed + Rate * Participants`) so student charity organisers can test ticket prices and attendance scenarios instantly.",
    },
    "close": {
        "summary": [
            "Suppress `\u00d7` (`3ab`), write division as fractions (`x/4`), and enclose substituted negative values in brackets.",
            "Only **like terms** (identical variables and exponents) combine under addition/subtraction.",
            "**Distributive Law:** `a(b + c) \u2261 ab + ac` (watch negative multipliers!).",
            "Solve linear equations by applying identical inverse operations to both sides, and verify by substitution.",
            "Distinguish **expressions**, **equations**, **identities**, and **formulae**.",
        ],
        "glossary": [
            ["Variable", "A letter symbol representing an unspecified or changing number."],
            ["Coefficient", "The signed numerical factor multiplying the variable part of a term."],
            ["Constant term", "A term containing no variables, whose value stays fixed."],
            ["Like terms", "Terms having identical variable letters raised to identical exponents."],
            ["Expression", "A combination of numbers, variables, and operations with no equality sign."],
            ["Equation", "A mathematical statement equating two expressions (`LHS = RHS`), solved for unknown(s)."],
            ["Identity (`\u2261`)", "An equality that holds true for every permissible value of its variable(s)."],
            ["Formula", "An equation expressing a rule linking two or more real-world or geometric quantities."],
        ],
        "reflections": [
            "**Factual:** Why is `5x - 2 = 13` an equation whereas `5(x - 2) \u2261 5x - 10` is an identity?",
            "**Conceptual:** How does the rectangular area model make the distributive law visually undeniable?",
            "**Debatable:** Why did mathematics spend over two thousand years using rhetorical word equations before adopting symbolic notation in the 16th\u201317th centuries?",
        ],
        "next_note": "In **Chapter 9 (*Angles, Polygons and Geometric Constructions*)**, we combine deductive geometric axioms with Chapter 8 equations to prove angle relationships across lines, triangles, and polygons.",
    },
}

_QPACK = build_chapter_qpack(8)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
