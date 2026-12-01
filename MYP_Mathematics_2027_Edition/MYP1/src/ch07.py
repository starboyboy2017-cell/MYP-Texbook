"""MYP 1 Chapter 7: Patterns, Sequences and Generalisation."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "linear sequences, function machines and generalisation",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 7,
        "branch": "Algebra",
        "kicker": "Branch \u00b7 Algebra \u00b7 Pattern to Formula",
        "title": "Patterns, Flowcharts, Sequences and Generalisation",
        "title_lines": ["Patterns, Flowcharts,", "Sequences and Generalisation"],
        "lead": "From Islamic geometric tilings and West African Kente rhythms to function machines and arithmetic rules `u_n = an + b` that leap directly to the thousandth stage.",
        "soi": "Generalizing visual and numerical patterns into algebraic representations uncovers enduring relationships through abstract thinking.",
        "key_concept": "Relationships",
        "related": ["Patterns", "Generalization", "Representation"],
        "global_context": "Personal and cultural expression",
        "lens": "metacognition and abstract thinking",
        "concept_link": "Moving from diagrams to `n`th-term rules links **patterns** and **representation**, turning observed **relationships** into a testable **generalization**.",
        "gc_link": "Exploring **Personal and cultural expression** (*metacognition and abstract thinking*), pattern generalisation trains us to step back and notice how we build abstract rules.",
        "factual": "How does a position-to-term rule differ from a term-to-term flowchart rule, and how is it found from constant first differences?",
        "conceptual": "Why does a constant step between consecutive terms always create a linear relationship between position and value?",
        "debatable": "Can a handful of observed terms ever guarantee one unique generalization, or could infinitely many patterns fit the same start?",
        "objectives": [
            "Generate and extend sequences using both term-to-term (recursive) and position-to-term (explicit `u_n`) rules.",
            "Model two-step input\u2013output mappings using function machines and reverse them using inverse operations.",
            "Derive and justify the `n`-th term `u_n = dn + (u_1 - d)` of increasing and decreasing linear sequences from diagrams and tables.",
            "Explore famous non-linear sequences (square, cube, triangular, geometric, and Fibonacci) and test membership algebraically.",
        ],
        "opener_art": D.opener_ch07,
        "art_caption": "Growing tile configurations alongside a two-step algebraic function machine.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 2 & 3 (Directed Arithmetic, Squares & Cubes)",
        "intro": "Check your fluency with constant signed jumps (`-4` each step), inverse operations, and perfect squares before generalising to `n`.",
        "diag_fn": D.tile_pattern,
        "diag_h": 58,
        "diag_caption": "A growing L-tile sequence starting with 1 corner tile and adding 3 border tiles per stage.",
    },
    "explore": {
        "title": "Caf\u00e9 Courtyard Tables \u2014 Counting 100 Tables Without Drawing Them!",
        "scenario": "One square caf\u00e9 table seats `4` diners (`1` on each side). Pushing `2` tables end-to-end seats `6` diners; pushing `3` tables end-to-end seats `8` diners.",
        "diag_fn": D.tile_pattern,
        "diag_h": 62,
        "diag_kwargs": {"base": 4, "add": 2, "stages": 3, "title": "Tables n="},
        "diag_caption": "2 end seats stay fixed while each table contributes 2 side seats (top and bottom): S_n = 2n + 2.",
        "steps": [
            "Record `(n, S_n)` for `n = 1, 2, 3, 4, 5` tables (`4, 6, 8, 10, 12`). What is the constant increase per extra table?",
            "Look structurally at the row of `n` tables: how many diners sit along the top edge (`n`), bottom edge (`n`), and two ends (`2`)?",
            "Combine those parts into a single formula `S_n` and predict `S_{100}` in two seconds!",
            "How many tables `n` are needed to seat `74` diners in one long banquet row?",
        ],
        "discovery": "Counting **structurally** (`n` top `+ n` bottom `+ 2` ends `= 2n + 2`) both discovers the position-to-term rule **and** proves why it holds for *every* positive integer `n` (`S_{100} = 202`; `2n + 2 = 74 \u21d2 n = 36`).",
    },
    "sections": [
        {
            "num": "7.1",
            "title": "Sequences, Term-to-Term Rules & Function Machines",
            "crit": "A, B, C",
            "rel": ["Patterns", "Representation"],
            "paragraphs": [
                "A **sequence** is an ordered list of terms `u_1, u_2, u_3, \u2026, u_n, \u2026` indexed by position `n \u2208 {1, 2, 3, \u2026}`. A **term-to-term rule** tells you how to step from one term to the next (e.g., *'start at `5`, add `3` each time'*), whereas a **position-to-term rule** (`u_n = 3n + 2`) computes any term directly from its position `n`.",
                "A **function machine** chains operations on an input `x` to produce output `y`. Reversing the machine runs the **inverse operations in reverse order** (*last on, first off\u2014like taking off shoes before socks!*).",
            ],
            "worked_examples": [
                {
                    "title": "Forward & Inverse Two-Step Function Machines",
                    "problem": "A function machine applies `\u00d7 4` followed by `- 5`. (a) Write the output for input `x`. (b) Find the output when `x = 7`. (c) Find the input when the output is `31`.",
                    "steps": [
                        ("Part (a) algebraic rule", "x \u2192 4x \u2192 4x - 5", "Multiply first, then subtract 5"),
                        ("Part (b) evaluate at x = 7", "4(7) - 5 = 28 - 5 = 23", "Direct substitution"),
                        ("Part (c) reverse in opposite order", "(31 + 5) \u00f7 4 = 36 \u00f7 4 = 9", "Undo -5 with +5, then undo \u00d74 with \u00f74"),
                    ],
                    "answer": "(a) `4x - 5`;  (b) `23`;  (c) `x = 9`",
                    "diag_fn": D.func_machine,
                    "diag_h": 52,
                    "diag_kwargs": {"op1": "\u00d7 4", "op2": "- 5", "inp": "x", "out": "4x - 5"},
                },
            ],
        },
        {
            "num": "7.2",
            "title": "Linear (Arithmetic) Sequences & Finding the `n`-th Term",
            "crit": "A, B, C",
            "rel": ["Generalization", "Relationships"],
            "paragraphs": [
                "Whenever the **first difference** `d = u_{n+1} - u_n` between consecutive terms is constant, the sequence is **linear** (or **arithmetic**). Stepping from `u_1` to `u_n` takes `(n - 1)` jumps of size `d`: `u_n = u_1 + (n - 1)d = dn + (u_1 - d)`.",
                "Notice that `u_0 = u_1 - d` is simply the *'zeroth term'* found by stepping one jump backwards before `u_1`!",
            ],
            "why_it_works": (
                "Why Constant First Difference `d` Gives `u_n = dn + u_0`",
                "Compare any sequence of constant jump `d` (say `7, 11, 15, 19, \u2026`, jump `+4`) against the multiples of `4` (`4, 8, 12, 16, \u2026 = 4n`). Every term sits a fixed offset `+3` above `4n`, where `3 = 7 - 4 = u_0`. Hence `u_n = 4n + 3`!",
            ),
            "worked_examples": [
                {
                    "title": "Increasing & Decreasing Arithmetic `n`-th Terms",
                    "problem": "Find `u_n` and `u_{30}` for:  (a) `5, 11, 17, 23, \u2026`   (b) `42, 37, 32, 27, \u2026`.",
                    "steps": [
                        ("Part (a): d = +6, u_0 = 5 - 6 = -1", "u_n = 6n - 1   \u21d2   u_{30} = 6(30) - 1 = 179", "Check n=1: 6(1)-1 = 5 \u2713"),
                        ("Part (b): d = -5, u_0 = 42 - (-5) = 47", "u_n = 47 - 5n   \u21d2   u_{30} = 47 - 150 = -103", "Check n=2: 47 - 10 = 37 \u2713"),
                    ],
                    "answer": "(a) `u_n = 6n - 1`, `u_{30} = 179`;  (b) `u_n = 47 - 5n`, `u_{30} = -103`",
                },
                {
                    "title": "Testing Whether a Number Belongs to a Sequence",
                    "problem": "Decide algebraically whether `134` and `200` are terms of `u_n = 7n - 6`.",
                    "steps": [
                        ("Test 134", "7n - 6 = 134 \u21d2 7n = 140 \u21d2 n = 20 (positive integer!)", "Yes: 134 is the 20th term"),
                        ("Test 200", "7n - 6 = 200 \u21d2 7n = 206 \u21d2 n = 29.428\u2026 (not an integer)", "No: 200 falls between u_{29}=197 and u_{30}=204"),
                    ],
                    "answer": "`134` is `u_{20}` (**Yes**); `200` is **not** a term (**No**)",
                },
            ],
        },
        {
            "num": "7.3",
            "title": "Visual Geometric Patterns & Collinear Sequence Graphs",
            "crit": "B, C",
            "rel": ["Representation", "Generalization"],
            "paragraphs": [
                "Plotting `(n, u_n)` on coordinate axes places discrete dots along the straight line `y = dn + u_0` (we do **not** join the dots continuously when `n` can only be whole stage numbers `1, 2, 3, \u2026`).",
                "In MYP **Criterion B** investigations, writing two equivalent structural expressions (say `1 + 3n` from `1` central tile plus `3` arms of length `n`, and `4 + 3(n-1)` from Stage 1 plus `(n-1)` steps) provides a rock-solid **geometric justification** of your rule.",
            ],
            "worked_examples": [
                {
                    "title": "Generalising & Justifying a Cross-Tile Pattern",
                    "problem": "A cross pattern has `1` centre square surrounded by `4` arms, each of `(n - 1)` squares in Stage `n` (`Stage 1 = 1`, `Stage 2 = 5`, `Stage 3 = 9`). Find and justify `u_n`, and determine which stage uses `101` squares.",
                    "steps": [
                        ("Structural count", "u_n = 1 + 4(n - 1) = 4n - 3", "1 centre + 4 arms of length (n-1)"),
                        ("Verify at n = 3", "4(3) - 3 = 9 \u2713", "Matches diagram"),
                        ("Solve for 101 squares", "4n - 3 = 101 \u21d2 4n = 104 \u21d2 n = 26", "Stage 26"),
                    ],
                    "answer": "`u_n = 4n - 3`; Stage `26`",
                },
            ],
        },
        {
            "num": "7.4",
            "title": "Special Non-Linear Sequences: Squares, Triangulars, Geometric & Fibonacci",
            "crit": "A, B",
            "rel": ["Patterns", "Relationships"],
            "paragraphs": [
                "Not every pattern grows by a constant difference! Recognising classic non-linear families prepares you for MYP 3\u20135 quadratic and exponential modelling:",
                "\u2022 **Square numbers:** `1, 4, 9, 16, 25, \u2026` (`u_n = n^2`, first differences `3, 5, 7, 9, \u2026`).\n\u2022 **Cube numbers:** `1, 8, 27, 64, 125, \u2026` (`u_n = n^3`).\n\u2022 **Triangular numbers:** `1, 3, 6, 10, 15, 21, \u2026` (`T_n = n(n+1)/2`, sums `1+2+\u2026+n`).\n\u2022 **Geometric sequences:** constant multiplier `r` (`3, 6, 12, 24, \u2026`, `u_n = 3 \u00d7 2^{n-1}`).\n\u2022 **Fibonacci sequence:** `1, 1, 2, 3, 5, 8, 13, 21, 34, \u2026` (`F_n = F_{n-1} + F_{n-2}`).",
            ],
            "did_you_know": ("Pingala, Virahanka & Fibonacci Across Continents", "Centuries before **Leonardo of Pisa (Fibonacci)** published *Liber Abaci* (1202), Indian prosodists **Pingala** and **Virahanka** (~600\u2013700 CE) discovered `1, 2, 3, 5, 8, 13, \u2026` while counting Sanskrit poetic rhythms made of short (`1`-beat) and long (`2`-beat) syllables!"),
            "worked_examples": [
                {
                    "title": "Handshakes & Triangular Numbers `T_n = n(n+1)/2`",
                    "problem": "(a) Calculate the `15`th triangular number `T_{15}`.  (b) If `12` delegates each shake hands once with every other delegate, how many handshakes occur?",
                    "steps": [
                        ("Part (a) formula", "T_{15} = 15 \u00d7 16 / 2 = 120", "Pair 1+15, 2+14, ..."),
                        ("Part (b) 11 + 10 + ... + 1 = T_{11}", "T_{11} = 11 \u00d7 12 / 2 = 66 handshakes", "Each of 12 shakes 11 hands \u00f7 2"),
                    ],
                    "answer": "(a) `120`;  (b) `66` handshakes",
                },
                {
                    "title": "Shifted Square & Geometric Sequences",
                    "problem": "Identify a position-to-term rule `u_n` for:  (a) `4, 7, 12, 19, 28, \u2026`   (b) `5, 15, 45, 135, \u2026`.",
                    "steps": [
                        ("Compare (a) with n^2 = 1,4,9,16,25", "Each term is 3 more than n^2 \u21d2 u_n = n^2 + 3", "Check n=5: 25+3 = 28 \u2713"),
                        ("Constant ratio in (b)", "15/5 = 45/15 = 3 \u21d2 u_n = 5 \u00d7 3^{n-1}", "Check n=4: 5 \u00d7 27 = 135 \u2713"),
                    ],
                    "answer": "(a) `u_n = n^2 + 3`;  (b) `u_n = 5 \u00d7 3^{n-1}`",
                },
            ],
        },
        {
            "num": "7.5",
            "title": "Algorithmic Flowcharts & Iterative Loop Tracing",
            "crit": "A, B, C",
            "rel": ["Patterns", "Representation"],
            "paragraphs": [
                "An **algorithmic flowchart** turns a rule into visual instructions: **ovals** mark *Start / Stop*, **rectangles** execute calculations (`n \u2190 2n + 1`), and **diamonds** ask a `Yes / No` decision question that can loop back to generate a sequence automatically!",
            ],
            "worked_examples": [
                {
                    "title": "Tracing a Looping Sequence Flowchart",
                    "problem": "A flowchart starts with `x = 3`, repeats the step `x \u2190 2x - 1`, and stops as soon as `x > 20`. List every value of `x` generated and state the final output.",
                    "steps": [
                        ("Pass 1 (x = 3 \u2264 20)", "x \u2190 2(3) - 1 = 5 (5 \u2264 20 \u2192 loop)", "Record trace table"),
                        ("Passes 2 & 3", "x \u2190 2(5) - 1 = 9 (loop);   x \u2190 2(9) - 1 = 17 (loop);   x \u2190 2(17) - 1 = 33 > 20 \u2192 STOP!", "4 iterations"),
                    ],
                    "answer": "Trace `3 \u2192 5 \u2192 9 \u2192 17 \u2192 33`; final output `33`",
                    "diag_fn": D.flowchart_diagram,
                    "diag_h": 58,
                    "diag_kwargs": {"start_lbl": "Start x = 3", "step1": "x \u2190 2x - 1", "decision": "x > 20?", "yes_lbl": "Stop (33)", "no_lbl": "Repeat"},
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Gauss's Pairing Trick for `1 + 2 + 3 + \u2026 + n`",
        "Write `S = 1 + 2 + \u2026 + n` forwards and `S = n + (n-1) + \u2026 + 1` backwards beneath it. Each of the `n` vertical columns sums to `(n + 1)`, so `2S = n(n + 1) \u21d2 S = n(n + 1)/2`!",
    ),
    "mispractice": [
        {"title": "Writing `u_n = u_1 n + d` Instead of `dn + (u_1 - d)`", "work": ["Sequence 7, 10, 13, 16, ... (starts at 7, adds 3):", "u_n = 7n + 3."], "fix": "Line 2 error: multiplier of `n` is the **jump `3`**, not `u_1`! `u_n = 3n + 4` (check `n=1: 3+4=7`)."},
        {"title": "Proportional Scaling Myth on Non-Proportional Sequences", "work": ["In u_n = 3n + 2, Stage 5 has 17 tiles. Stage 10?", "Double Stage 5: 2 \u00d7 17 = 34 tiles."], "fix": "Line 2 error: doubling `3(5)+2` doubles the `+2` constant wrongly! `u_{10} = 3(10)+2 = 32`."},
        {"title": "Reversing a Function Machine in Forward Order", "work": ["Machine: \u00d73 then +4 gives 19. Find input:", "19 \u00f7 3 - 4 = 2.33."], "fix": "Line 2 error: undo `+4` **first**, then `\u00f73`: `(19 - 4) \u00f7 3 = 15 \u00f7 3 = 5`."},
        {"title": "Sign Error on Decreasing Arithmetic `u_0`", "work": ["Sequence 20, 17, 14, 11, ... (d = -3):", "u_n = -3n + 17."], "fix": "Line 2 error: stepping *backwards* from `20` adds `+3`: `u_0 = 23 \u21d2 u_n = 23 - 3n` (at `n=1`, `23-3=20`)."},
        {"title": "Assuming Every Sequence Is Linear Without Checking Differences", "work": ["Sequence 2, 4, 8, 16, ...:", "Jump from 2 to 4 is +2, so next after 16 is 18."], "fix": "Line 2 error: differences are `+2, +4, +8` (doubling geometric sequence `\u00d72`), so next term is `32`."},
        {"title": "Accepting Fractional `n` as Sequence Membership", "work": ["Is 50 in u_n = 4n + 1?", "4n + 1 = 50 \u21d2 n = 12.25, so yes (term 12.25)."], "fix": "Line 2 error: position `n` must be a **positive integer** (`1, 2, 3, \u2026`), so `50` is NOT in the sequence."},
        {"title": "Using `3 \u00d7 2^n` Instead of `3 \u00d7 2^{n-1}` at `n = 1`", "work": ["n-th term of 3, 6, 12, 24, ...:", "u_n = 3 \u00d7 2^n."], "fix": "Line 2 error: at `n=1`, `3\u00d72^1 = 6 \u2260 3`! Correct formula: `u_n = 3 \u00d7 2^{n-1}`."},
        {"title": "Joining Discrete `(n, u_n)` Dots Into a Continuous Line for Negative `n`", "work": ["Graph tile counts (n, 2n+1):", "Draws continuous line extending to n = -4."], "fix": "Line 2 error: physical tile stages exist only at discrete integers `n \u2208 {1, 2, 3, \u2026}`."},
    ],
    "applications": {
        "title": "Phyllotaxis Spirals, Modular Architecture, Stadium Seating & Coding Loops",
        "intro": "Sunflower florets pack in opposing Fibonacci spirals (`21` clockwise, `34` anticlockwise), modular solar arrays add fixed panels per bay (`an + b`), and computer `for`-loops step index variables across arithmetic progressions.",
        "diag_fn": D.linear_graph,
        "diag_h": 62,
        "diag_kwargs": {"xlim": (0, 5), "ylim": (0, 16), "lines": ((3, 1, "u_n = 3n + 1"),), "points": [(1, 4, "u1"), (2, 7, "u2"), (3, 10, "u3"), (4, 13, "u4")]},
        "diag_caption": "Collinear discrete points (n, 3n + 1) showing constant rise +3 per +1 step in n.",
        "subject_links": [
            "**Sciences (Botany & Chemistry):** Fibonacci phyllotaxis in pinecones/sunflowers and homologous alkane series `C_n H_{2n+2}`!",
            "**Arts & Textiles:** West African Kente geometric strip progressions and Islamic star-polygon borders.",
            "**Digital Design:** Loop counters (`for i in range(start, stop, step)`).",
        ],
    },
    "atl_service": {
        "atl_category": "Creative & Critical Thinking Skills",
        "atl_title": "Always Test Your General Rule on `n = 1, 2, 3` Immediately",
        "atl_text": "The moment you write down a candidate formula `u_n`, substitute `n = 1, 2, 3` mentally. If `u_1` or `u_2` misses your table by even `1`, you will catch and fix the offset in five seconds!",
        "service_title": "School Amphitheatre & Event Chair-Layout Planner",
        "service_text": "Create a reusable formula sheet for student council events showing exact chair counts, aisle widths, and row totals `S_n` for `n` rows of curved assembly seating.",
    },
    "close": {
        "summary": [
            "A **term-to-term rule** steps from `u_n` to `u_{n+1}`; a **position-to-term rule** gives `u_n` directly in terms of `n`.",
            "Reversing a function machine applies **inverse operations in reverse order**.",
            "Every sequence with constant first difference `d` has explicit formula `u_n = dn + (u_1 - d)`.",
            "A target `T` belongs to `u_n` if and only if solving `u_n = T` yields a positive integer `n \u2208 \u2124^+`.",
            "Recognise key non-linear sequences: squares `n^2`, cubes `n^3`, triangulars `n(n+1)/2`, geometric `a r^{n-1}`, and Fibonacci.",
        ],
        "glossary": [
            ["Sequence", "An ordered list of numbers `u_1, u_2, u_3, \u2026` indexed by positive integers `n`."],
            ["Term (`u_n`)", "The element at position `n` in a sequence."],
            ["Term-to-term rule", "A recursive rule generating each term from previous term(s)."],
            ["Position-to-term rule", "An explicit formula giving `u_n` directly as a function of `n`."],
            ["Linear (Arithmetic) sequence", "A sequence with constant first difference `d = u_{n+1} - u_n`."],
            ["Common difference (`d`)", "The constant signed amount added from each term to the next in an arithmetic sequence."],
            ["Triangular numbers", "Sums `1 + 2 + \u2026 + n = n(n+1)/2` (`1, 3, 6, 10, 15, \u2026`)."],
            ["Fibonacci sequence", "`1, 1, 2, 3, 5, 8, \u2026`, where `F_n = F_{n-1} + F_{n-2}`."],
        ],
        "reflections": [
            "**Factual:** How can you tell from a difference table in five seconds whether a sequence is linear?",
            "**Conceptual:** Why does structural counting of a geometric diagram *prove* `u_n`, whereas checking a table for `n = 1..4` only *suggests* `u_n`?",
            "**Debatable:** Consider circle regions cut by chords between `n` points: `1, 2, 4, 8, 16`... then `31` at `n = 6`! What does *Moser's circle problem* teach us about inductive leaps?",
        ],
        "next_note": "In **Chapter 8 (*Algebraic Expressions, Equations and Formulae*)**, we build the full symbolic toolkit to manipulate expressions, expand brackets, and solve equations.",
    },
}

_QPACK = build_chapter_qpack(7, n_wes=7)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
