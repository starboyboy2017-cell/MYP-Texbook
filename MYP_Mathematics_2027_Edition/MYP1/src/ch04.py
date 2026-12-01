"""MYP 1 Chapter 4: Factors, Multiples and Prime Factorisation."""
import diagrams as D
from chapter_builder import assemble_chapter, build_answers_table
from qgen_myp1 import build_chapter_qpack

SPEC = {
    "topic_short": "prime factorisation, HCF and LCM",
    "unit_test_min": 40,
    "meta": {
        "chapter_no": 4,
        "branch": "Number",
        "kicker": "Branch \u00b7 Number \u00b7 Multiplicative Atoms",
        "title": "Factors, Multiples and Prime Factorisation",
        "title_lines": ["Factors, Multiples and", "Prime Factorisation"],
        "lead": "Every integer greater than 1 is built from a unique fingerprint of prime numbers\u2014unlocking divisibility proofs, synchronised cycles, zero-waste packaging, and modern cryptography.",
        "soi": "Through deductive logic, prime patterns establish unique multiplicative equivalence and guarantee the validity of digital security.",
        "key_concept": "Logic",
        "related": ["Patterns", "Equivalence", "Validity"],
        "global_context": "Fairness and development",
        "lens": "authority, security and freedom",
        "concept_link": "Factor trees use deductive **logic** to uncover prime **patterns**, proving the **validity** of HCF and LCM solutions through multiplicative **equivalence**.",
        "gc_link": "Linked to **Fairness and development** (*authority, security and freedom*), prime building blocks protect private communication and fair resource scheduling.",
        "factual": "How do divisibility tests, factor trees, and Venn diagrams identify prime factorisations, highest common factors, and lowest common multiples?",
        "conceptual": "Why must the number one be excluded from the primes to preserve the logical validity of unique prime factorisation?",
        "debatable": "Does society's digital security rely too heavily on the assumption that factoring giant prime products will remain practically impossible?",
        "objectives": [
            "Apply and justify divisibility tests for `2, 3, 4, 5, 6, 8, 9, 10` using place-value decompositions.",
            "Distinguish prime, composite, and unit (`1`) integers using the Sieve of Eratosthenes and `\u221an` trial bounds.",
            "Express any integer `n \u2265 2` uniquely in canonical prime-power form (`p_1^{a_1} p_2^{a_2} \u2026`).",
            "Compute `HCF` and `LCM` via prime exponents and Venn diagrams, and verify `HCF(a,b) \u00d7 LCM(a,b) = ab`.",
        ],
        "opener_art": D.opener_ch04,
        "art_caption": "Factor tree decomposition of 60 alongside a prime-factor Venn diagram for HCF and LCM.",
    },
    "before_you_start": {
        "prereq_ref": "MYP 1 Chapters 1 & 3 (Place Value, Multiplication & Index Form)",
        "intro": "Check your fluency with factor pairs, multiples, and index notation (`2^3 \u00d7 3^2`) before proving why prime decomposition is unique.",
        "diag_fn": D.factor_tree,
        "diag_h": 62,
        "diag_caption": "Regardless of the initial factor split, every complete factor tree of 60 ends at {2, 2, 3, 5}.",
    },
    "explore": {
        "title": "Two Students, Two Different Splits, One Identical Prime DNA",
        "scenario": "Amina starts factoring `72` as `8 \u00d7 9`, while Mateo starts as `6 \u00d7 12` and Yuki starts as `2 \u00d7 36`. Each keeps splitting composite numbers until no further splits are possible.",
        "diag_fn": D.factor_tree,
        "diag_h": 66,
        "diag_kwargs": {"root": 72, "pair1": (8, 9), "leaves": ((2, 4), (3, 3))},
        "diag_caption": "Splitting 72 = 8 \u00d7 9 yields three 2s and two 3s: 72 = 2^3 \u00d7 3^2.",
        "steps": [
            "Complete all three students' factor trees (`8\u00d79`, `6\u00d712`, and `2\u00d736`) down to prime leaves.",
            "Write the prime leaves of each tree in ascending order using exponents.",
            "Test what would go wrong with uniqueness if `1` were allowed as a prime leaf (`72 = 2^3 \u00d7 3^2 \u00d7 1 \u00d7 1 \u00d7 \u2026`).",
            "Conjecture a universal theorem about the prime factors of every integer `n \u2265 2`.",
        ],
        "discovery": "By the **Fundamental Theorem of Arithmetic** (Euclid, *Elements* Book IX), every integer `n \u2265 2` factors into primes in **one and only one way** up to the order of factors\u2014which is precisely why `1` is defined as neither prime nor composite!",
    },
    "sections": [
        {
            "num": "4.1",
            "title": "Factors, Multiples & Place-Value Divisibility Proofs",
            "crit": "A, C",
            "rel": ["Patterns", "Validity"],
            "paragraphs": [
                "An integer `d \u2265 1` is a **factor** (or **divisor**) of `n` if `n = d \u00d7 q` for some integer `q` (zero remainder); equivalently, `n` is a **multiple** of `d`. Factor pairs always straddle `\u221an`: once trial divisors pass `\u221an`, every complementary partner has already appeared.",
                "Divisibility shortcuts are not magic tricks\u2014they follow directly from Chapter 1 place value! For example, any `3`-digit number `100a + 10b + c = 99a + 9b + (a + b + c)` is a multiple of `9` (`9(11a + b)`) **plus its digit sum `a + b + c`**, proving the `3` and `9` digit-sum tests!",
            ],
            "table": {
                "head": ["Divisor", "Fast Divisibility Test", "Structural Reason"],
                "rows": [
                    ["`2` / `5` / `10`", "Units digit even / `0,5` / `0`", "`10 = 2 \u00d7 5`, so tens & higher columns are divisible by `2, 5, 10`"],
                    ["`4` / `8`", "Last `2` digits div by `4` / last `3` by `8`", "`100 = 4 \u00d7 25` and `1,000 = 8 \u00d7 125`"],
                    ["`3` / `9`", "Sum of digits divisible by `3` / `9`", "`10^k - 1 = 99\u20269` is always a multiple of `9` (and `3`)"],
                    ["`6`", "Divisible by **both** `2` and `3`", "`2` and `3` are coprime (`HCF(2,3) = 1`)"],
                ],
                "caption": "Place-value divisibility tests and why they always hold.",
            },
            "worked_examples": [
                {
                    "title": "Listing Factor Pairs & Applying Divisibility Tests",
                    "problem": "(a) List all positive factors of `84` systematically.  (b) Test whether `5,724` is divisible by `4`, `6`, and `9`.",
                    "steps": [
                        ("Test up to \u221a84 \u2248 9.16", "(1,84), (2,42), (3,28), (4,21), (6,14), (7,12)", "12 factors in 6 pairs"),
                        ("Check 5,724", "Last 2 digits 24 \u00f7 4 = 6 (div by 4 & even); digit sum 5+7+2+4 = 18 (div by 9 & 3)", "Even & div by 3 \u21d2 div by 6"),
                    ],
                    "answer": "(a) `1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84`;  (b) Divisible by **all three** (`4, 6, 9`)",
                },
            ],
        },
        {
            "num": "4.2",
            "title": "Prime Numbers, Eratosthenes' Sieve & Unique Factorisation",
            "crit": "A, B",
            "rel": ["Logic", "Equivalence"],
            "paragraphs": [
                "A **prime number** has **exactly two** distinct positive factors (`1` and itself): `2, 3, 5, 7, 11, 13, 17, 19, 23, 29, \u2026`. Notice that **`2` is the only even prime**; every larger even integer is divisible by `2` and hence **composite** (three or more factors). The integer **`1`** has only one factor, so it is **neither prime nor composite**.",
                "Around 240 BCE in Alexandria, **Eratosthenes** devised an elegant sieve: cross out multiples of `2, 3, 5, 7` up to `100` (since `11^2 = 121 > 100`, every composite `\u2264 100` has a prime factor `\u2264 7`), and the `25` surviving integers are all primes below `100`!",
            ],
            "definition": ("Canonical Prime-Power Factorisation", "Every integer `n \u2265 2` can be written uniquely as `n = p_1^{a_1} \u00d7 p_2^{a_2} \u00d7 \u2026 \u00d7 p_k^{a_k}` with primes `p_1 < p_2 < \u2026 < p_k` and exponents `a_i \u2265 1`, giving `(a_1+1)(a_2+1)\u2026(a_k+1)` total positive factors."),
            "did_you_know": ("Prime Numbers Protect Global Internet Traffic", "Every encrypted HTTPS message and mobile banking transfer relies on the asymmetry of **RSA / public-key cryptography**: multiplying two `300`-digit primes takes milliseconds, whereas factoring their `600`-digit product back into primes would take classical supercomputers millennia!"),
            "worked_examples": [
                {
                    "title": "Prime-Power Factorisation & Counting Total Divisors",
                    "problem": "Express `360` in canonical prime-power form and calculate how many positive factors `360` possesses.",
                    "steps": [
                        ("Split 360 = 36 \u00d7 10", "36 = 2^2 \u00d7 3^2   and   10 = 2 \u00d7 5", "Combine common primes"),
                        ("Collect exponents", "360 = 2^3 \u00d7 3^2 \u00d7 5^1", "Canonical ascending order"),
                        ("Count divisors", "(3 + 1)(2 + 1)(1 + 1) = 4 \u00d7 3 \u00d7 2 = 24 factors", "Choices 0..a_i for each prime"),
                    ],
                    "answer": "`360 = 2^3 \u00d7 3^2 \u00d7 5`; `24` positive factors",
                },
                {
                    "title": "Making a Perfect Square via Prime Exponents",
                    "problem": "Find the smallest positive integer `k` such that `252k` is a perfect square, and find `\u221a(252k)`.",
                    "steps": [
                        ("Prime-factor 252", "252 = 4 \u00d7 63 = 2^2 \u00d7 3^2 \u00d7 7^1", "Perfect squares have ALL even exponents"),
                        ("Pair odd exponent", "7^1 needs one more 7 \u21d2 k = 7", "252 \u00d7 7 = 2^2 \u00d7 3^2 \u00d7 7^2"),
                        ("Take square root", "\u221a(2^2 \u00d7 3^2 \u00d7 7^2) = 2 \u00d7 3 \u00d7 7 = 42", "Halve every exponent"),
                    ],
                    "answer": "`k = 7` and `\u221a(252k) = 42`",
                },
            ],
        },
        {
            "num": "4.3",
            "title": "Highest Common Factor (`HCF`) & Lowest Common Multiple (`LCM`)",
            "crit": "A, C",
            "rel": ["Equivalence", "Patterns"],
            "paragraphs": [
                "Placing the prime factors of `a` and `b` (with multiplicity) into a two-circle **prime Venn diagram** reveals both quantities at a glance: the **intersection** product is `HCF(a, b)` (taking the *minimum* exponent of each shared prime), while the **union** product of all three regions is `LCM(a, b)` (taking the *maximum* exponent of every prime).",
                "Multiplying `HCF(a,b) \u00d7 LCM(a,b)` counts the overlap twice and the outer regions once\u2014exactly matching `a \u00d7 b`!",
            ],
            "why_it_works": (
                "Venn Proof That `HCF(a, b) \u00d7 LCM(a, b) = a \u00d7 b`",
                "Let `L` be the product of primes only in `a`, `M` the overlap product (`HCF`), and `R` the product only in `b`. Then `a = L \u00b7 M`, `b = M \u00b7 R`, `HCF = M`, and `LCM = L \u00b7 M \u00b7 R`. Therefore `HCF \u00d7 LCM = M \u00b7 (LMR) = (LM)(MR) = a \u00d7 b`!",
                D.venn2,
                "Prime Venn regions for a = 24 (left: 2\u00d72=4) and b = 30 (right: 5) with overlap HCF = 2\u00d73 = 6.",
                {"label_a": "24", "label_b": "30", "only_a": "2, 2", "both": "2, 3", "only_b": "5", "outside": "1", "u_label": "Primes"},
            ),
            "worked_examples": [
                {
                    "title": "Finding HCF & LCM Using Prime Powers",
                    "problem": "Find `HCF(84, 126)` and `LCM(84, 126)` and verify `HCF \u00d7 LCM = 84 \u00d7 126`.",
                    "steps": [
                        ("Factor both integers", "84 = 2^2 \u00d7 3^1 \u00d7 7^1;   126 = 2^1 \u00d7 3^2 \u00d7 7^1", "Align common primes"),
                        ("Min powers \u2192 HCF", "HCF = 2^1 \u00d7 3^1 \u00d7 7^1 = 42", "Shared prime intersection"),
                        ("Max powers \u2192 LCM", "LCM = 2^2 \u00d7 3^2 \u00d7 7^1 = 252", "Check: 42 \u00d7 252 = 10,584 = 84 \u00d7 126"),
                    ],
                    "answer": "`HCF = 42`, `LCM = 252`",
                },
            ],
        },
        {
            "num": "4.4",
            "title": "Modelling Equal Partitioning (`HCF`) vs Periodic Cycles (`LCM`)",
            "crit": "A, D",
            "rel": ["Validity", "Systems"],
            "paragraphs": [
                "In contextual problems, ask one decisive question: am I **splitting/tiling** quantities into equal smaller pieces without remainder (**`HCF`**), or **repeating** cycles forward until events coincide (**`LCM`**)?",
                "For three quantities `a, b, c`, use prime exponents directly (`min` exponent for `3`-number `HCF`, `max` exponent for `3`-number `LCM`); note that `HCF(a,b,c) \u00d7 LCM(a,b,c)` does *not* generally equal `abc`, so prime exponents are essential!",
            ],
            "worked_examples": [
                {
                    "title": "Zero-Waste Square Tiling (HCF Model)",
                    "problem": "A community mural wall `420 cm` wide by `180 cm` high is covered with identical largest-possible square ceramic tiles without cutting. Find the tile side length and total number of tiles.",
                    "steps": [
                        ("Recognise equal division", "Tile side s must divide both 420 and 180 \u21d2 s = HCF(420, 180)", "Maximise s"),
                        ("Compute HCF", "420 = 2^2\u00d73\u00d75\u00d77,  180 = 2^2\u00d73^2\u00d75 \u21d2 HCF = 2^2\u00d73\u00d75 = 60 cm", "Largest square edge"),
                        ("Count grid tiles", "(420 \u00f7 60) \u00d7 (180 \u00f7 60) = 7 \u00d7 3 = 21 tiles", "7 columns by 3 rows"),
                    ],
                    "answer": "`60 cm` square tiles; `21` tiles total",
                },
                {
                    "title": "Three-Gear / Satellite Cycle Coincidence (LCM Model)",
                    "problem": "Three cogwheels with `16`, `24`, and `30` teeth mesh at marked teeth. How many teeth must pass the contact point before all three marks align again, and how many turns has the `16`-tooth wheel made?",
                    "steps": [
                        ("Prime-factor each tooth count", "16 = 2^4,   24 = 2^3 \u00d7 3,   30 = 2 \u00d7 3 \u00d7 5", "Three-cycle coincidence \u21d2 LCM"),
                        ("Take max prime exponents", "LCM = 2^4 \u00d7 3^1 \u00d7 5^1 = 240 teeth", "First common multiple"),
                        ("Find revolutions of 16-tooth gear", "240 \u00f7 16 = 15 complete turns", "24-tooth: 10 turns; 30-tooth: 8 turns"),
                    ],
                    "answer": "`240` teeth (`15` revolutions of the `16`-tooth wheel)",
                },
            ],
        },
    ],
    "challenge_spotlight": (
        "Euclid's Infinite Primes Proof (300 BCE)",
        "Suppose finitely many primes `p_1, p_2, \u2026, p_k` existed, and form `N = p_1 p_2 \u2026 p_k + 1`. Dividing `N` by any `p_i` leaves remainder `1`, so none of `p_1, \u2026, p_k` divides `N`! Yet `N > 1` must have a prime factor\u2014proving infinitely many primes exist.",
    ),
    "mispractice": [
        {"title": "Classifying `1` as a Prime Number", "work": ["List primes up to 10:", "1, 2, 3, 5, 7 (5 primes)."], "fix": "Line 2 error: `1` has only **one** positive factor (`1`), not two! The primes up to `10` are `2, 3, 5, 7` (`4` primes)."},
        {"title": "Forgetting `2` Is Prime ('All Primes Are Odd')", "work": ["Smallest prime number:", "3, since 2 is even."], "fix": "Line 2 error: `2` has factors `1` and `2` (exactly two), so `2` is the smallest (and unique even) prime."},
        {"title": "Leaving Composite Leaves in Prime Factorisation", "work": ["Prime factorisation of 90:", "90 = 2 \u00d7 5 \u00d7 9."], "fix": "Line 2 error: `9 = 3^2` is composite! Complete decomposition: `90 = 2 \u00d7 3^2 \u00d7 5`."},
        {"title": "Using Addition Instead of Multiplication in Factor Trees", "work": ["Split 24:", "24 = 20 + 4 \u2192 2\u00d710 and 2\u00d72."], "fix": "Line 2 error: factor trees split by **multiplication** (`24 = 4 \u00d7 6`), never addition."},
        {"title": "Swapping `HCF` and `LCM`", "work": ["Find HCF(12, 18):", "Multiples: 12, 24, 36 and 18, 36 \u2192 HCF = 36."], "fix": "Line 2 error: `36` is `LCM(12,18)`. Common *factors* of `12` and `18` give `HCF(12,18) = 6`."},
        {"title": "Multiplying Three Numbers Directly for `3`-Way LCM", "work": ["Find LCM(6, 10, 15):", "(6 \u00d7 10 \u00d7 15) \u00f7 HCF(6,10,15) = 900 \u00f7 1 = 900."], "fix": "Line 2 error: `HCF\u00d7LCM = ab` holds for **two** numbers, not three! Max prime powers of `2\u00d73, 2\u00d75, 3\u00d75` give `LCM = 2\u00d73\u00d75 = 30`."},
        {"title": "Assuming `91` Is Prime Without Checking `7`", "work": ["Is 91 prime?", "Not even, digit sum 10, doesn't end in 5 \u2192 91 is prime!"], "fix": "Line 2 error: must check primes up to `\u221a91 \u2248 9.5`, including `7`: `91 = 7 \u00d7 13` is composite!"},
        {"title": "Testing Divisibility by `12` Using `2` and `6`", "work": ["Is 18 divisible by 12?", "18 is divisible by 2 and by 6, and 2\u00d76 = 12, so yes!"], "fix": "Line 2 error: `2` and `6` are **not coprime** (`HCF(2,6)=2`). Test divisibility by `12` using coprime factors `3` and `4` (`18` fails `4`)."},
    ],
    "applications": {
        "title": "Public-Key Security, Cicada Life Cycles, Gear Trains & Relief Logistics",
        "intro": "Periodical *Magicicada* broods emerge every `13` or `17` **prime** years so predators with `2`-, `3`-, or `4`-year cycles rarely synchronise with them (`LCM(13, 3) = 39` years!), while engineers choose coprime gear-tooth counts (`HCF = 1`) to distribute wear evenly across every tooth.",
        "diag_fn": D.venn2,
        "diag_h": 60,
        "diag_kwargs": {"label_a": "Gear 16", "label_b": "Gear 25", "only_a": "2^4", "both": "1", "only_b": "5^2", "outside": "", "u_label": "Coprime"},
        "diag_caption": "Coprime gears (16 and 25 teeth, HCF = 1) ensure every tooth on Gear A meets every tooth on Gear B before repeating.",
        "subject_links": [
            "**Sciences (Biology & Physics):** Prime-year cicada evolution and acoustic beat frequencies (`LCM` of wave periods).",
            "**Digital Design:** RSA public-key encryption and ISBN/credit-card check-digit modular tests.",
            "**Music:** Polyrhythms (`3` against `4` resolving every `LCM(3,4) = 12` sub-beats).",
        ],
    },
    "atl_service": {
        "atl_category": "Thinking & Organization Skills",
        "atl_title": "Prime-Column Alignment Tables",
        "atl_text": "Write prime factorisations in dedicated vertical columns (`2`s under `2`s, `3`s under `3`s, `5`s under `5`s, `7`s under `7`s, inserting `p^0 = 1` where absent). Reading down each column makes `HCF` (minimum exponent) and `LCM` (maximum exponent) effortless and error-free.",
        "service_title": "Community Food-Bank Fair Parcel Optimiser",
        "service_text": "Help a local food drive partition donated rice bags, canned beans, and cooking-oil bottles into identical family parcels using `HCF` reasoning, or identify small top-up purchases that dramatically increase common divisor options.",
    },
    "close": {
        "summary": [
            "Place-value structure explains fast divisibility tests for `2, 3, 4, 5, 6, 8, 9, 10`.",
            "A **prime** has exactly two positive factors; `1` is neither prime nor composite; `2` is the unique even prime.",
            "**Fundamental Theorem of Arithmetic:** every integer `n \u2265 2` has a unique prime-power decomposition `p_1^{a_1} \u2026 p_k^{a_k}` with `(a_1+1)\u2026(a_k+1)` total divisors.",
            "`HCF` takes minimum shared prime exponents (Venn overlap); `LCM` takes maximum prime exponents (Venn union); for two integers, `HCF(a,b) \u00d7 LCM(a,b) = ab`.",
            "Equal partitioning/tiling uses `HCF`; coinciding periodic cycles use `LCM`.",
        ],
        "glossary": [
            ["Factor (Divisor)", "An integer `d \u2265 1` that divides `n` with zero remainder."],
            ["Multiple", "Any product `k \u00d7 d` of an integer `d`."],
            ["Prime number", "An integer `p \u2265 2` with exactly two positive factors (`1` and `p`)."],
            ["Composite number", "An integer `n \u2265 4` having three or more positive factors."],
            ["Coprime (Relatively prime)", "Integers whose Highest Common Factor equals `1` (`HCF(a,b) = 1`)."],
            ["Prime factorisation", "Expressing an integer uniquely as a product of prime powers."],
            ["HCF / GCD", "The largest positive integer dividing every number in a given set."],
            ["LCM", "The smallest positive integer that is a multiple of every number in a given set."],
        ],
        "reflections": [
            "**Factual:** Why do we stop testing prime divisors of `N` as soon as `p^2 > N`?",
            "**Conceptual:** How are prime numbers to multiplication what unit `1`s are to addition?",
            "**Debatable:** Should quantum-resistant cryptography replace prime-factorisation encryption now, before large quantum computers exist?",
        ],
        "next_note": "In **Chapter 5 (*Fractions, Decimals and Equivalence*)**, `HCF` simplifies fractions in a single step while `LCM` builds lowest common denominators.",
    },
}

_QPACK = build_chapter_qpack(4)
ANSWERS = build_answers_table(SPEC, _QPACK)
GLOSSARY = SPEC["close"]["glossary"]


def build(bk):
    assemble_chapter(bk, SPEC, _QPACK)
