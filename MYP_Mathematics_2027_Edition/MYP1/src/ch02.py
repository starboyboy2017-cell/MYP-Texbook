"""MYP 1 Chapter 2: Directed Numbers and the Four Operations."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "directed numbers and signed operations",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 2,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Signed Systems",
        "title": "Directed Numbers and the Four Operations",
        "title_lines": ["Directed Numbers and", "the Four Operations"],
        "lead": "Sub-zero temperatures, ocean trenches, financial ledgers, and vector displacements all demand numbers that encode both magnitude and direction.",
        "soi": "Logical sign systems extend quantity in opposite directions so that scientists and citizens can track net change across the natural world.",
        "key_concept": "Logic",
        "related": ["Systems", "Quantity", "Change"],
        "global_context": "Scientific and technical innovation",
        "lens": "the natural world and its laws",
        "concept_link": "Number-line **logic** keeps directed **systems** consistent so opposite **quantities** combine predictably whenever temperatures or elevations **change**.",
        "gc_link": "Connected to **Scientific and technical innovation** (*the natural world and its laws*), directed numbers model ocean depths, sub-zero climates, and energy transfers.",
        "factual": "What rules govern ordering, adding, subtracting, multiplying, and dividing positive and negative quantities?",
        "conceptual": "Why does the internal logic of number systems require subtracting a negative quantity to produce a positive change?",
        "debatable": "Are negative quantities real features of the natural world, or human-invented systems for describing opposite change?",
        "objectives": [
            "Position, compare, and order positive and negative integers and decimals on horizontal and vertical number lines.",
            "Add and subtract directed numbers fluently using both number-line displacements and zero-pair counter models.",
            "Prove and apply the sign laws for multiplying and dividing directed numbers.",
            "Evaluate multi-step expressions and real-world changes involving directed numbers and powers.",
        ],
        "opener_art": D.opener_ch02,
        "art_caption": "Directed displacements across zero alongside zero-pair (+1 / -1) counter cancellation.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapter 1 (Number Lines, Ordering & Place Value)",
        "intro": "Refresh your confidence with reading scales, comparing magnitudes, and applying inverse operations (`+` and `-`) on positive numbers before extending past zero.",
        "diag_fn": D.number_line,
        "diag_h": 56,
        "diag_caption": "Extending the Chapter 1 ray symmetrically left of 0 creates the full directed number line.",
    },
    "explore": {
        "title": "Hot Cubes (`+1`) and Cold Cubes (`-1`) in a Thermal Cauldron",
        "scenario": "Suppose dropping `1` hot cube (`+1`) raises a potion's temperature by `1\u00b0C`, while dropping `1` cold cube (`-1`) lowers it by `1\u00b0C`. One `+1` cube and one `-1` cube together form a **zero pair** with net effect `0\u00b0C`.",
        "diag_fn": D.integer_chips,
        "diag_h": 64,
        "diag_kwargs": {"pos": 5, "neg": 3, "caption": "5 hot (+1) and 3 cold (-1) cubes leave +2"},
        "diag_caption": "Three zero pairs cancel to 0, leaving +2.",
        "steps": [
            "Start at `0\u00b0C` and **add** `4` cold cubes: `0 + (-4)`. What is the new temperature?",
            "Now **remove** (subtract!) `3` cold cubes from `-4\u00b0C`: `(-4) - (-3)`. Does removing cold make the cauldron warmer or colder?",
            "Start with `2` hot cubes (`+2`) and add `2` zero pairs (`+2 + (-2)` so the value is still `+2`), then remove `3` cold cubes: `(+2) - (-3)`. What remains?",
            "State a single rule rewriting `a - (-b)` as an addition.",
        ],
        "discovery": "Removing `-b` removes downward pull, producing the exact same upward shift as adding `+b`: **`a - (-b) = a + b`** for all real numbers `a, b`.",
    },
    "sections": [
        {
            "num": "2.1",
            "title": "Integers, Directed Decimals & Ordering Across Zero",
            "crit": "A, C",
            "rel": ["Systems", "Quantity"],
            "paragraphs": [
                "The **integers** `\u2124 = {\u2026, -3, -2, -1, 0, 1, 2, 3, \u2026}` unite positive whole numbers, their **additive inverses** (opposites `-n`), and `0` (which is neither positive nor negative). Including fractions and decimals produces the **directed rational numbers**.",
                "On a horizontal number line, numbers increase strictly from **left to right**: `-7 < -2.5 < -0.4 < 0 < 1.8`. Notice that while `7 > 2.5` in distance from zero (**absolute value** `|-7| = 7`), `-7` lies further left and is therefore *less than* `-2.5`.",
            ],
            "definition": ("Additive Inverse & Absolute Value", "Every number `a` has a unique **additive inverse** `-a` satisfying `a + (-a) = 0`. Its **absolute value** `|a|` is its non-negative distance from `0` on the number line."),
            "worked_examples": [
                {
                    "title": "Ordering Directed Integers & Decimals",
                    "problem": "Order `-3.4,  1.2,  -3.08,  0,  -0.9` from smallest to largest and find `|-3.4| - |-0.9|`.",
                    "steps": [
                        ("Separate negatives, 0, positives", "Negatives: -3.40, -3.08, -0.90; then 0; then 1.2", "-3.40 lies furthest left"),
                        ("Write inequality chain", "-3.4 < -3.08 < -0.9 < 0 < 1.2", "Left-to-right order"),
                        ("Evaluate magnitudes", "|-3.4| - |-0.9| = 3.4 - 0.9 = 2.5", "Distances from 0 are positive"),
                    ],
                    "answer": "`-3.4 < -3.08 < -0.9 < 0 < 1.2`; difference of magnitudes `= 2.5`",
                },
            ],
        },
        {
            "num": "2.2",
            "title": "Adding & Subtracting Directed Numbers",
            "crit": "A, C",
            "rel": ["Change", "Equivalence"],
            "paragraphs": [
                "Every addition or subtraction of directed numbers can be visualised either by cancelling **zero pairs** (`(+1) + (-1) = 0`) or by walking along the number line from the starting value.",
                "Crucially, **subtraction is adding the additive inverse**: `a - b = a + (-b)`. Thus subtracting `+5` moves `5` left (`a + (-5)`), whereas subtracting `-5` moves `5` right (`a + 5`).",
            ],
            "key_idea": ("Adjacent Sign Simplification for Addition & Subtraction", [
                "`a + (+b) = a + b`   and   `a - (-b) = a + b`  *(matching adjacent signs simplify to `+`)*.",
                "`a + (-b) = a - b`   and   `a - (+b) = a - b`  *(opposite adjacent signs simplify to `-`)*.",
            ]),
            "worked_examples": [
                {
                    "title": "Adding & Subtracting Across Zero",
                    "problem": "Calculate:  (a) `-8 + 13`   (b) `-4 - 9`   (c) `-6 - (-15)`.",
                    "steps": [
                        ("Part (a)", "-8 + 13 = +5", "8 units to reach 0, plus 5 more right"),
                        ("Part (b)", "-4 - 9 = -4 + (-9) = -13", "Move 9 further left from -4"),
                        ("Part (c)", "-6 - (-15) = -6 + 15 = +9", "Subtracting -15 adds +15"),
                    ],
                    "answer": "(a) `5`;  (b) `-13`;  (c) `9`",
                    "diag_fn": D.number_line,
                    "diag_h": 56,
                    "diag_kwargs": {"vmin": -8, "vmax": 10, "step": 2, "marks": ((-6, "-6"), (9, "+9")), "jumps": ((-6, 9, "+15"),)},
                },
                {
                    "title": "Real-World Elevation & Temperature Change",
                    "problem": "A Dead Sea research sensor at `-412 m` is lifted to a hill station at `+365 m`. What is its vertical change in elevation?",
                    "steps": [
                        ("Form final minus initial", "\u0394h = (+365) - (-412)", "Change = new - original"),
                        ("Add opposite", "365 + 412 = 777 m", "412 m up to sea level + 365 m above"),
                    ],
                    "answer": "`+777 m`",
                },
            ],
        },
        {
            "num": "2.3",
            "title": "Multiplying & Dividing Directed Numbers",
            "crit": "A, B, C",
            "rel": ["Logic", "Patterns"],
            "paragraphs": [
                "Repeated addition explains why `3 \u00d7 (-4) = (-4) + (-4) + (-4) = -12`, and commutativity gives `(-4) \u00d7 3 = -12`. What about `(-3) \u00d7 (-4)`? Both pattern continuation (`3\u00d7(-4)=-12, 2\u00d7(-4)=-8, 1\u00d7(-4)=-4, 0\u00d7(-4)=0, (-1)\u00d7(-4)=+4, \u2026`) and the distributive law prove beyond doubt that the product of two negatives is **positive**.",
                "Because division is the inverse of multiplication (`(-12) \u00f7 (-4) = +3` since `(+3)\u00d7(-4) = -12`), multiplication and division obey the exact same sign symmetry.",
            ],
            "why_it_works": (
                "Distributive Proof That `(-a)(-b) = +ab`",
                "Evaluate `(-3) \u00d7 [4 + (-4)]` in two ways. Since `4 + (-4) = 0`, the expression equals `(-3) \u00d7 0 = 0`. Expanding by the distributive law gives `(-3)(4) + (-3)(-4) = -12 + (-3)(-4) = 0`. Adding `12` to both sides forces `(-3)(-4) = +12`!",
            ),
            "did_you_know": ("Chinese Counting Rods (200 BCE)", "In *The Nine Chapters on the Mathematical Art* (*Jiuzhang Suanshu*), Han-dynasty mathematicians represented positive numbers with **red** bamboo rods and negative numbers with **black** rods\u2014over `1,500` years before negative numbers gained acceptance in Europe."),
            "worked_examples": [
                {
                    "title": "Signed Products & Quotients",
                    "problem": "Evaluate:  (a) `(-7) \u00d7 6`   (b) `(-56) \u00f7 (-8)`   (c) `(-2) \u00d7 (-5) \u00d7 (-3)`.",
                    "steps": [
                        ("Part (a)", "(-7) \u00d7 6 = -42", "Opposite signs \u2192 negative"),
                        ("Part (b)", "(-56) \u00f7 (-8) = +7", "Same signs \u2192 positive"),
                        ("Part (c)", "[(-2) \u00d7 (-5)] \u00d7 (-3) = (+10) \u00d7 (-3) = -30", "3 negative factors (odd) \u2192 negative"),
                    ],
                    "answer": "(a) `-42`;  (b) `7`;  (c) `-30`",
                },
            ],
        },
        {
            "num": "2.4",
            "title": "Combined Operations & Powers with Directed Numbers",
            "crit": "A, C",
            "rel": ["Systems", "Simplification"],
            "paragraphs": [
                "When combining `+`, `-`, `\u00d7`, `\u00f7`, brackets, and powers on directed numbers, respect the **hierarchy of operations** strictly and watch bracket scope around negative bases: `(-4)^2 = (-4)\u00d7(-4) = +16`, whereas `-4^2 = -(4\u00d74) = -16`!",
                "When substituting negative values into algebraic expressions (previewing Chapter 8), always wrap the substituted negative number in parentheses first so its sign is squared or multiplied properly.",
            ],
            "worked_examples": [
                {
                    "title": "Order of Operations with Signed Numbers",
                    "problem": "Evaluate `(-3)^2 - 4 \u00d7 (-5) + (-18) \u00f7 3`.",
                    "steps": [
                        ("Evaluate power", "(-3)^2 = (-3) \u00d7 (-3) = +9", "Negative base inside brackets"),
                        ("Multiply and divide", "9 - (-20) + (-6)", "4\u00d7(-5) = -20 and (-18)\u00f73 = -6"),
                        ("Add and subtract left-to-right", "9 + 20 - 6 = 23", "Subtracting -20 adds +20"),
                    ],
                    "answer": "`23`",
                },
                {
                    "title": "Signed Decimal Financial & Science Balance",
                    "problem": "A research buoy battery loses `-1.4 V` per day for `3` cloudy days, then gains `+2.6 V` on a sunny day from an initial charge of `12.0 V`. Find the final voltage.",
                    "steps": [
                        ("Write single expression", "V = 12.0 + 3 \u00d7 (-1.4) + 2.6", "3 days of -1.4 V change"),
                        ("Multiply then combine", "V = 12.0 - 4.2 + 2.6 = 10.4 V", "7.8 + 2.6 = 10.4"),
                    ],
                    "answer": "`10.4 V`",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Parity of Negative Factors",
        "In any non-zero product `a_1 \u00d7 a_2 \u00d7 \u2026 \u00d7 a_n`, count how many factors `k` are negative: if `k` is **even**, all negatives pair into positives (`> 0`); if `k` is **odd**, one negative remains unpaired (`< 0`).",
    ),
    "mispractice": [
        {"title": "'Two Minuses Always Make a Plus' Overgeneralisation", "work": ["Calculate -6 - 4:", "There are two minus signs, so -6 - 4 = +10."], "fix": "Line 2 error: `-6 - 4 = (-6) + (-4) = -10`. 'Two negatives give positive' applies to `(-6)\u00d7(-4)` or `-(-4)`, NOT adding two debts!"},
        {"title": "Reversing Order on Negative Decimals", "work": ["Which is greater, -2.3 or -2.8?", "Since 2.8 > 2.3, -2.8 > -2.3."], "fix": "Line 2 error: `-2.3` is closer to `0` (to the right of `-2.8`), so `-2.3 > -2.8`."},
        {"title": "Confusing `(-5)^2` with `-5^2`", "work": ["Evaluate (-5)^2:", "-(5 \u00d7 5) = -25."], "fix": "Line 2 error: brackets include the sign, so `(-5)^2 = (-5)\u00d7(-5) = +25`."},
        {"title": "Subtracting instead of Finding Directed Difference", "work": ["Temperature rises from -7\u00b0C to +12\u00b0C. Find the rise:", "12 - 7 = 5\u00b0C."], "fix": "Line 2 error: rise `= 12 - (-7) = 12 + 7 = 19\u00b0C`."},
        {"title": "Sign Slip on Odd Power of Negative Base", "work": ["Evaluate (-2)^3:", "(-2)\u00d7(-2)\u00d7(-2) = +8."], "fix": "Line 2 error: three negative factors (odd count) give `-8`."},
        {"title": "Adding Before Multiplying in Signed BIDMAS", "work": ["Evaluate 10 + (-3) \u00d7 4:", "7 \u00d7 4 = 28."], "fix": "Line 2 error: multiply before adding: `10 + (-12) = -2`."},
        {"title": "Dropping Sign in Quotient", "work": ["Calculate 36 \u00f7 (-9):", "36 \u00f7 9 = +4."], "fix": "Line 2 error: positive divided by negative is negative \u2192 `-4`."},
        {"title": "Misreading Zero-Pair Cancellation", "work": ["6 positive chips and 9 negative chips:", "9 - 6 = +3."], "fix": "Line 2 error: `3` **negative** chips remain after `6` zero pairs cancel \u2192 `-3`."},
    ],
    "applications": {
        "title": "Cryogenics, Subsea Bathymetry, UTC Offsets & Micro-Finance Ledgers",
        "intro": "Scientists, oceanographers, pilots, and cooperative treasurers rely on directed numbers whenever measurements cross a reference zero\u2014whether freezing point (`0\u00b0C`), mean sea level (`0 m`), Prime Meridian (`UTC+0`), or a zero account balance.",
        "diag_fn": D.integer_chips,
        "diag_h": 58,
        "diag_kwargs": {"pos": 4, "neg": 6, "caption": "Net carbon flux: +4 Mt absorbed vs -6 Mt emitted = -2 Mt"},
        "diag_caption": "Signed balance models apply directly to net-zero climate accounting.",
        "subject_links": [
            "**Sciences:** Celsius vs Kelvin (`K = \u00b0C + 273.15`) scales, electric charge (`+e` protons vs `-e` electrons), and velocity vectors.",
            "**Individuals & Societies:** Trade surpluses/deficits, net migration, and elevation profiles from ocean trenches to mountain peaks.",
            "**Design:** CNC router `x, y, z` signed toolpath offsets (`-z` plunge depth).",
        ],
    },
    "atl_service": {
        "atl_category": "Communication & Thinking Skills",
        "atl_title": "Parentheses Around Every Negative Substitution",
        "atl_text": "Develop the non-negotiable habit of enclosing every negative number in parentheses whenever you substitute or multiply (`x^2 - 2x` at `x = -3` becomes `(-3)^2 - 2(-3) = 9 + 6 = 15`). This single communication habit eliminates over `80%` of sign errors in algebra!",
        "service_title": "Student Cooperative Treasury & Transparent Ledger Workshop",
        "service_text": "Design a clean spreadsheet and visual poster for a student-run charity or eco-club showing credits (`+$`), debits (`-$`), and running net balances so every club member can audit funds transparently.",
    },
    "close": {
        "summary": [
            "Numbers on the horizontal scale increase strictly from left to right (`-8 < -3 < 0 < 2`).",
            "Every number `a` has an additive inverse `-a` with `a + (-a) = 0`; subtraction satisfies `a - b = a + (-b)`.",
            "Subtracting a negative adds a positive: `a - (-b) = a + b`.",
            "In multiplication and division, **same signs** yield `+` and **opposite signs** yield `-`.",
            "`(-a)^n` is positive for even `n` and negative for odd `n` (`a > 0`), whereas `-a^2 = -(a^2)`.",
            "Always apply BIDMAS hierarchy before combining signed additions and subtractions.",
        ],
        "glossary": [
            ["Directed number", "A number carrying both a sign (`+` or `-`) for direction and a non-negative magnitude."],
            ["Integer", "Any element of `\u2124 = {\u2026, -2, -1, 0, 1, 2, \u2026}`."],
            ["Additive inverse", "The opposite `-a` of `a` such that `a + (-a) = 0`."],
            ["Zero pair", "One `+1` unit paired with one `-1` unit, whose combined sum is `0`."],
            ["Absolute value (`|a|`)", "The non-negative distance of `a` from `0` on the number line."],
            ["Sign rule", "Same signs multiply/divide to `+`; opposite signs multiply/divide to `-`."],
            ["Net change", "Final directed value minus initial directed value (`x_{final} - x_{initial}`)."],
            ["Elevation", "Signed vertical height relative to mean sea level (`0 m`)."],
        ],
        "reflections": [
            "**Factual:** Why is `-4.1` greater than `-4.9` even though `4.9 > 4.1`?",
            "**Conceptual:** How do both the hot/cold counter model and the distributive law independently force `(-1)(-1) = +1`?",
            "**Debatable:** Would everyday thermometers be clearer if everyone switched to the Kelvin scale (where negative temperatures never occur)?",
        ],
        "next_note": "In **Chapter 3 (*Powers, Roots and Order of Operations*)**, we compress repeated multiplication into index notation, uncover index laws, and master nested operational hierarchies.",
    },
}

_QPACK = build_chapter_qpack(2)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
