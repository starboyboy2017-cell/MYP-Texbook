"""MYP Mathematics 4 — Chapter 15: Algorithms, Flowcharts, Networks and Graph Theory [EXTENDED]."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 15,
    "branch": "Algebra",
    "unit_title": "Computational Thinking, Eulerian Trails & Network Optimization",
    "title": "Algorithms, Flowcharts, Networks and Graph Theory [EXTENDED]",
    "kicker": "ALGEBRA & DISCRETE  \u00b7  STANDARD ALGORITHMS & [EXTENDED] NETWORKS",
    "key_concept": "Logic",
    "related_concepts": "Systems, Models, Simplification",
    "global_context": "Scientific and technical innovation",
    "exploration": "digital life, virtual environments and the Information Age",
    "soi": "Deterministic algorithmic logic and vertex-edge network models achieve dramatic simplification across routing and communication systems in the Information Age.",
    "factual": "How do flowchart trace tables, Eulerian degree rules, Kruskal/Prim minimum spanning trees, and Dijkstra's shortest-path algorithm work?",
    "conceptual": "Why does greedy cycle-free edge selection in Kruskal's algorithm logically guarantee a minimum-weight spanning tree for every connected network?",
    "debatable": "As routing and scheduling algorithms govern digital life, should critical public network models be legally required to be open and auditable?",
    "concept_link": "Abstracting maps into graph **models** uses algorithmic **logic** and structural **simplification** to optimise complex **systems**.",
    "gc_link": "Within **Scientific and technical innovation** (*digital life, virtual environments and the Information Age*), packet routing, fibre grids, and logistics run on graph theory.",
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (algorithmic trace invariants & greedy MST optimality) & Digital-literacy",
    "intro": (
        "Introduced in the 2020/2027 IB MYP Mathematics curriculum update and central to IB DP *Applications & "
        "Interpretation HL*, Chapter 15 pairs **Standard computational algorithms** (pseudocode, flowcharts, dry-run "
        "**trace tables**, Euclid's `GCD` algorithm, and iterative root bisection) with **`[EXTENDED]` Graph Theory & "
        "Networks**: **Euler's Königsberg Bridge Theorem**, **Handshaking Lemma (`\u03a3 deg = 2|E|`)**, **Hamiltonian "
        "cycles**, **Kruskal's & Prim's Minimum Spanning Tree (`MST`) algorithms**, and **Dijkstra's shortest-path "
        "algorithm**!"
    ),
    "objectives": [
        "Construct and dry-run **algorithmic trace tables** for loops, conditionals, Euclid's `GCD`, and Collatz/Horner evaluations.",
        "**`[EXTENDED]`** Apply the **Handshaking Lemma** `\u03a3 deg(v) = 2|E|` and classify connected graphs as **Eulerian** (`0` odd), **semi-Eulerian** (`2` odd), or neither, vs **Hamiltonian**.",
        "**`[EXTENDED]`** Find **Minimum Spanning Trees (`MST`)** of weighted networks (`|V| - 1` edges) using **Kruskal's** and **Prim's** greedy algorithms.",
        "**`[EXTENDED]`** Determine **shortest paths** across weighted networks using **Dijkstra's labelling algorithm**.",
    ],
    "prior": "MYP 1 Chapter 4 (`HCF/LCM`), MYP 2 Chapter 10 (Euler's `V - E + F = 2`), and MYP 4 Chapter 9 (Iteration)",
    "warmup_diag": lambda c, x, y, w, h: D.network_graph(c, x, y, w, h),
    "warmup_diag_h": 62,
    "explore": {
        "title": "Leonhard Euler & the Seven Bridges of Königsberg (`1736` — Birth of Graph Theory!)",
        "intro": "Citizens of Königsberg wondered whether anyone could stroll across all `7` river bridges connecting `4` landmasses (`A, B, C, D`) **exactly once** without swimming! The `4` landmasses had bridge counts (**degrees**) **`5, 3, 3, 3`**.",
        "steps": [
            "Every time you **enter AND leave** an intermediate landmass `X`, how many unused bridges at `X` get used up? (**`2` bridges—an EVEN number!**)",
            "So EVERY intermediate vertex on a walk using every edge once MUST have **even degree**! Only the **start** and **finish** (if different!) can have **odd degree**!",
            "Since Königsberg had **FOUR odd-degree landmasses (`5, 3, 3, 3`)**, what did Euler prove in `3` sentences?!",
        ],
        "conjecture": "**Euler's Theorem (`1736`):** A connected graph has a closed **Eulerian circuit** iff **`0` vertices have odd degree**, and an open **Eulerian trail** iff **`2` vertices have odd degree** (`starting at one odd vertex and ending at the other`)!",
    },
    "sections": [
        {
            "num": "15.1",
            "title": "Algorithms, Flowcharts & Dry-Run Trace Tables (`Standard`)",
            "Badge": "CRITERION A, C  \u2666  SYSTEMS  \u2666  COMPUTATIONAL THINKING",
            "paragraphs": [
                "An **algorithm** is a finite, unambiguous sequence of instructions guaranteed to terminate with a defined output. When tracing loops (`WHILE` / `FOR`), build a **column-by-column trace table** recording every variable update in exact chronological order—watch `S \u2190 S + i` (**assignment**, NOT algebraic `S = S + i`!) and boundary conditions (`< n` vs `\u2264 n`!).",
            ],
            "key_terms": [
                ("Trace table", "Step-by-step table tracking variable states across each loop iteration."),
                ("Minimum Spanning Tree (`MST`)", "Cycle-free connected subgraph spanning all `|V|` vertices using `|V|-1` edges of minimum total weight."),
            ],
        },
        {
            "num": "15.2",
            "title": "`[EXTENDED]` Graph Theory: Handshaking Lemma, Eulerian vs Hamiltonian",
            "Badge": "CRITERION A, B  \u2666  LOGIC  \u2666  [EXTENDED]",
            "paragraphs": [
                "Because every edge connects `2` endpoints, summing degrees across all vertices counts every edge twice: **`\u03a3 deg(v) = 2|E|`** (**Handshaking Lemma**—proving the number of odd-degree vertices in ANY graph is **always EVEN**!).\n"
                "**Crucial distinction:** **Eulerian** walks visit **every EDGE** once (`snowplough, street-sweeper, grit lorry`); **Hamiltonian** cycles visit **every VERTEX** once (`delivery van, Travelling Salesperson`)!",
            ],
        },
        {
            "num": "15.3",
            "title": "`[EXTENDED]` Minimum Spanning Trees: Kruskal's & Prim's Algorithms",
            "Badge": "CRITERION A, D  \u2666  SIMPLIFICATION  \u2666  [EXTENDED]",
            "paragraphs": [
                "Connecting `n` villages with fibre-optic cable or water pipes at **minimum total trench length** requires an **`MST`** (`always n - 1 edges, 0 cycles`):\n"
                "\u2022 **Kruskal's Algorithm (`Global edge-sort`):** sort ALL edges from cheapest to dearest; add each edge **unless it forms a cycle** with already-chosen edges; stop at `n - 1` edges.\n"
                "\u2022 **Prim's Algorithm (`Grow one connected tree`):** start at any vertex `A`; repeatedly add the **cheapest edge connecting a visited vertex to an UNVISITED vertex** (`works directly on distance tables too`!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.network_graph(c, x, y, w, h, edges=[("A", "C", "3*"), ("B", "C", "2*"), ("B", "D", "5*"), ("D", "E", "2*"), ("D", "F", "3*"), ("A", "B", "4"), ("C", "E", "6"), ("E", "F", "4")]),
                "h": 62,
                "cap": "[EXTENDED] Minimum Spanning Tree (*) connects all 6 nodes using 5 edges of minimum total weight 15.",
            },
        },
        {
            "num": "15.4",
            "title": "`[EXTENDED]` Dijkstra's Shortest-Path Algorithm",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  [EXTENDED]",
            "paragraphs": [
                "Beware: the **shortest path from `A` to `F` does NOT have to lie along the MST**! **Dijkstra's algorithm** (`non-negative weights`) assigns tentative distance `0` to `A` (`\u221e` elsewhere), permanently locks the unvisited vertex `u` with smallest label `d(u)`, and relaxes every neighbour `v` via **`d(v) \u2190 min(d(v), d(u) + w(u, v))`** until `F` is permanently locked!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Tracing Euclid's `GCD` Algorithm (`2,300` Years Old & Still Optimal!)",
            "problem": "Trace `WHILE b \u2260 0: r \u2190 a mod b; a \u2190 b; b \u2190 r; OUTPUT a` starting from `a = 252, b = 105`.",
            "steps": [
                ("Pass 1 (`252 = 2 \u00d7 105 + 42`)", "`r = 42, a \u2190 105, b \u2190 42`"),
                ("Pass 2 (`105 = 2 \u00d7 42 + 21`) & Pass 3 (`42 = 2 \u00d7 21 + 0`)", "Pass 2: `r = 21, a \u2190 42, b \u2190 21`; Pass 3: `r = 0, a \u2190 21, b \u2190 0` \u2192 `OUTPUT 21`!"),
            ],
            "answer": "`gcd(252, 105) = 21` (`in just 3 divisions`!)",
            "check": "`252 = 12 \u00d7 21` and `105 = 5 \u00d7 21` (`coprime 12, 5`) \u2713!",
        },
        {
            "title": "`[EXTENDED]` Handshaking Lemma Puzzle (`Impossible Graph Proof`!)",
            "problem": "Can a simple network of `7` people exist in which **every person shakes hands with exactly `3` others**?",
            "steps": [
                ("Sum degrees `\u03a3 deg = 7 \u00d7 3 = 21`", "By Handshaking Lemma, `2|E| = 21 \u21d2 |E| = 10.5`!"),
                ("Conclude by contradiction", "Edge count `|E|` must be an integer (`odd-degree count 7 is odd!`) \u21d2 **Impossible**!"),
            ],
            "answer": "Impossible (`\u03a3 deg = 21` is odd, violating `\u03a3 deg = 2|E|`)",
            "check": "`2`-second proof of something you could waste an hour trying to draw!",
        },
        {
            "title": "`[EXTENDED]` Snowplough Route (`Semi-Eulerian Start & Finish`)",
            "problem": "A park trail network has `6` junctions `A..F` with degrees `A:3, B:4, C:2, D:4, E:3, F:2`. `(a)` How many trail segments exist? `(b)` Can a ranger inspect every trail **once** without repeating any trail—and if so, where MUST they start and finish?",
            "steps": [
                ("`|E| = (3+4+2+4+3+2)/2 = 18/2 = 9` trails", "Count odd vertices: **`2` (`A` and `E`)**!"),
                ("Apply Euler's Theorem", "Semi-Eulerian! Yes—provided the ranger **starts at `A` and finishes at `E`** (or `E \u2192 A`)!"),
            ],
            "answer": "`(a) 9` trails; `(b)` Yes, starting at `A` (`or E`) and ending at `E` (`or A`)",
            "check": "To return to `A` (`closed circuit`), `1` extra pass along shortest path `E \u2192 A` is needed (`Chinese Postman preview!`).",
        },
        {
            "title": "`[EXTENDED]` Kruskal's Minimum Spanning Tree (`6` Campus Buildings)",
            "problem": "Find the MST weight of `6` buildings (`AB=4, AC=3, BC=2, BD=5, CE=6, DE=2, DF=3, EF=4`).",
            "steps": [
                ("Sort edges ascending", "`BC(2), DE(2), AC(3), DF(3), AB(4), EF(4), BD(5), CE(6)`"),
                ("Select greedily, skipping cycles!", "Add `BC(2)` \u2713, `DE(2)` \u2713, `AC(3)` \u2713, `DF(3)` \u2713; **skip `AB(4)`** (`cycle ABC`!); **skip `EF(4)`** (`cycle DEF`!); add `BD(5)` \u2713 (`5 = 6 - 1` edges, STOP!)"),
            ],
            "answer": "`MST = 2 + 2 + 3 + 3 + 5 = 15` (`edges BC, DE, AC, DF, BD`)",
            "check": "Prim from `A`: `AC(3) \u2192 CB(2) \u2192 BD(5) \u2192 DE(2) \u2192 DF(3) = 15` (`identical MST weight!`) \u2713.",
        },
        {
            "title": "`[EXTENDED]` Dijkstra's Shortest Path (`Proving Shortest Path \u2260 MST Path`!)",
            "problem": "On a `4`-node network `A, B, C, D` with `AB = 3, BC = 3, CD = 3, AD = 8`: compare the **MST path from `A` to `D`** against the **shortest path from `A` to `D`**!",
            "steps": [
                ("MST (`3` cheapest edges)", "`AB(3) + BC(3) + CD(3) = 9` (`walk A\u2192B\u2192C\u2192D along MST has length 9`!)"),
                ("Dijkstra shortest path `A \u2192 D`", "Direct edge `A \u2192 D` has length **`8 < 9`**!"),
            ],
            "answer": "Shortest path `A \u2192 D` is `8` (`direct`), whereas the MST path is `9`!",
            "check": "Classic misconception buster: MST minimises **whole-network cable**, NOT pairwise travel time!",
        },
        {
            "title": "Bisection Root-Finding Algorithm Trace (`1` Step)",
            "problem": "`f(x) = x^3 + x - 5` has `f(1) = -3 < 0` and `f(2) = 5 > 0` (`root in [1, 2]`). Perform **two** bisection iterations to narrow the interval to width `0.25`.",
            "steps": [
                ("Midpoint `m_1 = 1.5`: `f(1.5) = 3.375 + 1.5 - 5 = -0.125 < 0`", "Sign change lies in **`[1.5, 2.0]`**!"),
                ("Midpoint `m_2 = 1.75`: `f(1.75) = 5.359 + 1.75 - 5 = +2.109 > 0`", "Sign change lies in **`[1.5, 1.75]`** (`root \u2248 1.516`)!"),
            ],
            "answer": "`x \u2208 [1.5, 1.75]`",
            "check": "`10` bisections shrink interval `[1, 2]` by `1/2^{10} < 0.001`!",
        },
    ],
    "mispractices": [
        {"title": "Confusing Eulerian (`Every EDGE Once`) With Hamiltonian (`Every VERTEX Once`)!", "work": "Used odd-vertex degree test to check if a delivery van can visit `6` cities once.", "prompt": "Degrees test **Eulerian (`edges`: snowplough/postman)**; **Hamiltonian (`vertices`: delivery tour)** has NO simple degree test!", "fix": "Match problem goal first: **all roads (`Eulerian`)** vs **all nodes (`Hamiltonian`)**!"},
        {"title": "Picking `AB(4)` in Kruskal Without Noticing Cycle `A-C-B-A`!", "work": "Selected the `5` smallest weights `2, 2, 3, 3, 4 = 14` (`left {A,B,C} disconnected from {D,E,F}`!!).", "prompt": "A cycle wastes an edge and leaves another part disconnected!", "fix": "Sketch chosen edges as you go—**reject any edge whose two endpoints are ALREADY connected**!"},
        {"title": "Picking `6` Edges Instead of `|V| - 1 = 5` Edges for an MST on `6` Vertices!", "work": "Added `1` extra edge closing a loop.", "prompt": "Every tree on `n` vertices has **exact `n - 1` edges**!", "fix": "Stop immediately at `|V| - 1` edges."},
        {"title": "Assuming Shortest Path `A \u2192 F` Must Follow the Minimum Spanning Tree!", "work": "Read `A \u2192 F` distance off the MST.", "prompt": "Remember Worked Example 5 (`AD = 8 < 3+3+3 = 9`)!", "fix": "Use **Dijkstra** for point-to-point shortest paths, **Kruskal/Prim** for whole-network wiring!"},
        {"title": "Off-by-One Loop Execution on `WHILE i < 5` vs `WHILE i \u2264 5`!", "work": "Executed `i = 5` inside `WHILE i < 5`.", "prompt": "At `i = 5`, is `5 < 5` true or false?!", "fix": "`5 < 5` is **FALSE**—loop exits immediately!"},
        {"title": "Updating `a \u2190 b` Before Saving `r \u2190 a mod b` in Euclid/Swap Code!", "work": "`a \u2190 b; b \u2190 a` (`overwrote old a`!).", "prompt": "Computer variables overwrite instantly!", "fix": "Always compute/store into temporary `r` FIRST."},
        {"title": "Forgetting to Divide `\u03a3 deg` by `2` in Handshaking Lemma!", "work": "Reported `|E| = \u03a3 deg = 18` instead of `9`.", "prompt": "Each edge was counted at **both** ends!", "fix": "`|E| = (\u03a3 deg) / 2`."},
        {"title": "Applying Dijkstra When Network Has Negative-Weight Cycles", "work": "Locked tentative labels despite `-5` rebate edge.", "prompt": "Dijkstra requires **non-negative edge weights (`w \u2265 0`)**!", "fix": "Verify all edge weights `\u2265 0` before locking Dijkstra labels."},
    ],
    "challenge_spotlight": {
        "title": "`[EXTENDED]` Why Does `P vs NP` Million-Dollar Clay Prize Hinge on Eulerian vs Hamiltonian?!",
        "problem": "Determining whether a `10,000`-node network has an **Eulerian circuit** takes `0.001` seconds (`just check every degree is even`—Class `P`!). Why does determining whether an arbitrary `10,000`-node network has a **Hamiltonian cycle** stump the fastest supercomputers on Earth (`(n-1)!/2` tours—`NP-complete`)?!",
        "hint": "Local degree parity completely determines global Eulerian traversability—no local property characterises Hamiltonian cycles!",
        "solution_outline": "Proving whether a fast polynomial-time algorithm exists for Hamiltonian cycles (`P = NP` vs `P \u2260 NP`) carries a **`$1,000,000` Millennium Prize** from the Clay Mathematics Institute!",
    },
    "applications_title": "GPS Turn-by-Turn Routing (`Dijkstra`), Rural Micro-Grid Wiring (`Kruskal/Prim`), Municipal Gritters (`Euler`) & Cryptography (`Euclid`)",
    "idu": ("Digital Design / Computer Science & Geography", "Implementing Dijkstra's routing in Python and designing minimum-cost rural water/fibre networks."),
    "service": "Community Project: Using Eulerian street-circuits to optimize neighbourhood litter-pick sweeps and Kruskal MSTs for garden drip-irrigation piping (`Chapter 14`!).",
    "rubrics": default_rubrics(13, "Rural Solar Micro-Grid MST & Municipal Sweep Routing"),
    "summary": [
        "Algorithmic trace tables track each variable assignment chronologically through `WHILE`/`FOR` conditions.",
        "**`[EXTENDED]`** Handshaking Lemma: **`\u03a3 deg(v) = 2|E|`**; Eulerian circuit `\u21d4 0` odd vertices; Eulerian trail `\u21d4 2` odd vertices.",
        "**`[EXTENDED]`** Minimum Spanning Tree on `n` vertices has **`n - 1` edges** and `0` cycles (**Kruskal** or **Prim**).",
        "**`[EXTENDED]`** **Dijkstra's algorithm** finds minimum-weight paths from a source across non-negative networks.",
    ],
    "glossary": [
        ("Handshaking Lemma", "In any graph, the sum of all vertex degrees equals twice the number of edges (`2|E|`)."),
        ("Eulerian circuit / trail", "Closed / open walk traversing **every edge** of a graph exactly once."),
        ("Hamiltonian cycle", "Closed cycle visiting **every vertex** of a graph exactly once."),
        ("Kruskal / Prim algorithm", "Greedy algorithms guaranteed to construct a Minimum Spanning Tree."),
    ],
    "reflections": [
        "How incredible is it that snowplough routing (`Eulerian`) takes milliseconds while delivery-van routing (`Hamiltonian`) is a `$1,000,000` open problem?",
        "Why did Kruskal and Prim ALWAYS produce the exact same minimum total weight on every network?",
        "Now let's put ALL `15` chapters of *MYP Mathematics 4* into action in Chapter 16: **The MYP Community Project**!",
        "You'll use stratified sampling (`Ch 11`), quadratic/mensuration optimization (`Ch 4, 10`), finance (`Ch 2`), and networks (`Ch 13`) together!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
