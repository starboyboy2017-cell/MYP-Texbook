"""MYP Mathematics 5 — Chapter 17: The MYP Personal Project & On-Screen eAssessment Mastery."""
import diagrams as D
from qgen_myp5 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 17,
    "branch": "Statistics and Probability",
    "unit_title": "Year 5 Capstone: Personal Project Mathematical Modelling & eAssessment Mastery",
    "title": "The MYP Personal Project & On-Screen eAssessment Mastery",
    "kicker": "YEAR 5 CAPSTONE  \u00b7  PERSONAL PROJECT & ON-SCREEN eASSESSMENT (TASKS 1\u20133)  \u00b7  DP BRIDGE",
    "key_concept": "Form",
    "related_concepts": "Models, Validity, Generalization",
    "global_context": "Personal and cultural expression",
    "exploration": "entrepreneurship, practice and competency",
    "soi": "Synthesizing algebraic, geometric, statistical, and calculus forms into generalized models with tested validity demonstrates creative competency in the MYP Personal Project and eAssessment.",
    "factual": "How do Personal Project modelling cycles, Criterion B proof structures, Criterion D validity audits, and on-screen eAssessment strategies integrate Year 1–5 mathematics?",
    "conceptual": "Why does comparing two competing mathematical models—such as exponential versus logistic growth—deepen both generalization and real-world validity?",
    "debatable": "Does timed on-screen eAssessment or an open-ended Personal Project better reveal a student's true mathematical competency and creativity?",
    "concept_link": "Selecting the right mathematical **form** turns personal inquiry into testable **generalizations** and **models** judged by transparent real-world **validity**.",
    "gc_link": "Culminating in **Personal and cultural expression** (*entrepreneurship, practice and competency*), students apply five years of MYP mathematics to an original Personal Project.",
    "criteria": "A, B, C, D",
    "atl_focus": "Self-management (`120`-minute eAssessment pacing across Tasks 1\u20133) & Critical-thinking (Criterion B proof & Criterion D model critique)",
    "intro": (
        "Welcome to the **grand capstone of the five-volume** *MYP Mathematics 1\u20135 (2027 Flagship Edition)* **series**! "
        "Year 5 brings two defining milestones—and an exciting launchpad:\n"
        "1. **The MYP Personal Project** (`mandatory independent inquiry`): turning your product/outcome success criteria "
        "into rigorous, measurable mathematical models (`regression, cooling/logistic curves, calculus optimization, z-scores`).\n"
        "2. **The `2`-Hour MYP On-Screen Mathematics eAssessment (`Standard` or `Extended`)**: mastering the digital canvas, "
        "interactive simulators, equation editor, and exact mark-scheme architecture of **Task 1 (`Criteria A & C`)**, "
        "**Task 2 (`Criteria B & C`)**, and **Task 3 (`Criteria D & C`)**.\n"
        "3. **Your IB Diploma Bridge**: choosing confidently between **Mathematics: Analysis and Approaches (`AA SL / HL`)** "
        "and **Mathematics: Applications and Interpretation (`AI SL / HL`)**."
    ),
    "objectives": [
        "Embed quantitative success criteria, mathematical models, and data validation into all three **MYP Personal Project** criteria (`Planning, Applying Skills, Reflecting`).",
        "Execute the **`120`-minute (`~100`-mark) MYP On-Screen eAssessment** strategy across **Task 1 (`Knowing & Communicating`)**, **Task 2 (`Investigating Patterns`)**, and **Task 3 (`Real-Life Global Context Modelling`)**.",
        "Earn full **Criterion C (`Communicating`)** marks on-screen using the formula editor (`\u2248` vs `=`, defined variables, never calculator syntax `2.4E-5`!) and full **Criterion D (`Level 7\u20138`)** marks (`accuracy + real-life sense + model limitations & improvements`).",
        "Compare **IB DP `AA SL/HL` vs `AI SL/HL`** against your Standard/`[EXTENDED]` strengths and university goals.",
    ],
        "prior": "All 16 preceding chapters of *MYP Mathematics 5* and the five-volume *MYP Mathematics 1\u20135* continuum",
    "warmup_diag": lambda c, x, y, w, h: D.eassess_panel(
        c, x, y, w, h,
        title="IB MYP ON-SCREEN eASSESSMENT  \u00b7  120 MIN  \u00b7  TASKS 1, 2 & 3",
        left_fn=D.cum_freq_curve, left_kw=dict(xs=(0, 5, 10, 15, 20, 25), ys=(50, 280, 650, 890, 970, 995), xlab="t"),
        notes=("Task 1: Crit A & C (~50m)", "Task 2: Crit B & C (~25m)", "Task 3: Crit D & C (~25m)"),
    ),
    "warmup_diag_h": 64,
    "explore": {
        "title": "Anatomy of the `2`-Hour MYP On-Screen eAssessment: Where Every Single Criterion Mark Lives!",
        "intro": "Unlike paper exams with `30` disconnected questions, the IB MYP on-screen examination (`Standard` or `Extended`, `120 minutes`) is structured into **three purposeful assessment tasks**:",
        "steps": [
            "**Task 1 (`~50%` of marks, `~55 min` — Criteria `A` & `C`):** Multi-branch structured questions across Number, Algebra, Geometry/Trig, and Stats/Prob using interactive graphing/geometry media panels.",
            "**Task 2 (`~25%` of marks, `~32 min` — Criteria `B` & `C`):** Open-ended **Investigating Patterns** simulator—generate missing table rows, state predictions, formulate a general rule `u_n` in words & algebra, **verify** on a new unseen case, and **justify/prove** why the rule always holds!",
            "**Task 3 (`~25%` of marks, `~33 min` — Criteria `D` & `C`):** Extended **Global-Context Real-Life Modelling** challenge—identify variables, build & refine a mathematical model (e.g., upgrading unbounded exponential growth to a **logistic carrying-capacity model**!), justify **degree of accuracy**, and critique **real-world validity & model assumptions**!",
        ],
        "conjecture": "Students who know the exact rubric checklist for Task 2 (`Predict \u2192 Rule \u2192 Verify \u2192 Justify`) and Task 3 (`Identify \u2192 Model \u2192 Accuracy \u2192 Sense & Limitations`) routinely jump `2` full IB grade boundaries!",
    },
    "sections": [
        {
            "num": "17.1",
            "title": "Quantifying Your MYP Personal Project (`Planning, Applying ATL & Reflecting`)",
            "Badge": "PERSONAL PROJECT  \u2666  MODELS  \u2666  INDEPENDENT INQUIRY",
            "paragraphs": [
                "Whether your Personal Project builds a **solar desalination still**, composes **algorithmic music**, designs **sustainable fashion**, or codes a **mental-health study app**, embedding Year 5 mathematics makes your report stand out immediately:\n"
                "\u2022 **Criterion A (Planning — Measurable Success Criteria):** Replace vague goals (*'keeps water hot'*) with testable mathematical thresholds (*'Newton cooling constant `k \u2264 0.015 min^{-1}` so `T(60) \u2265 55\u00b0C`'* or *'survey sample `n \u2265 80` stratified across MYP 1\u20135 with mean usability `\u03bc \u2265 4.2/5` and `\u03c3 \u2264 0.7`'*).\n"
                "\u2022 **Criterion B (Applying Skills — ATL Evidence):** Showcase log-log or residual regression plots (`Ch 1 & 10`), `2 \u00d7 2` matrix/Bezier geometry (`Ch 3 & 9`), or calculus surface-area minimisation (`Ch 12`).\n"
                "\u2022 **Criterion C (Reflecting — Impact Evaluation):** Quantify before-vs-after improvement using paired box plots, `%` reduction, `z`-scores, and honest sample/model limitation analysis!",
            ],
            "key_terms": [
                ("Success specification", "Testable quantitative target (`units, tolerance, sample size`) defined in Planning."),
                ("Logistic model", "`P(t) = K / (1 + A e^{-rt})`, S-curve respecting finite carrying capacity `K`."),
            ],
        },
        {
            "num": "17.2",
            "title": "Mastering eAssessment Task 2 (`Investigating Patterns` — Criteria `B` & `C`)",
            "Badge": "CRITERION B, C  \u2666  GENERALIZATION  \u2666  TASK 2 CHECKLIST",
            "paragraphs": [
                "On Task 2, NEVER jump straight to typing a formula! Follow the **Five-Step Criterion B Ladder** explicitly:\n"
                "1. **Generate & Organise Data:** Complete all table rows accurately from the on-screen simulator.\n"
                "2. **Describe Patterns in Words AND Symbols:** State first/second differences (`constant 2nd diff 2a \u21d2 quadratic an^2 + bn + c`; `constant ratio r \u21d2 geometric u_1 r^{n-1}`).\n"
                "3. **State Explicit General Rule:** Define both variables clearly (e.g., *'Let `n \u2208 \u2124^+` be the stage number and `T_n` the number of struts: `T_n = 2n^2 + 3n + 1`'*).\n"
                "4. **VERIFY (`Crucial!`):** Test your formula on a **NEW stage `n` NOT used to derive `a, b, c`** AND count/compute that stage independently from the diagram (`both give 66 \u2713`)!\n"
                "5. **JUSTIFY / PROVE (`Level 7\u20138`):** Explain **structurally/algebraically** *why* stage `n` always decomposes into `2` `n \u00d7 n` grids plus `3` `n`-bars plus `1` corner (`never say 'it worked for n = 1, 2, 3 so it is proved'`)!",
            ],
        },
        {
            "num": "17.3",
            "title": "Mastering eAssessment Task 3 (`Global-Context Modelling` — Criteria `D` & `C`)",
            "Badge": "CRITERION D, C  \u2666  VALIDITY  \u2666  TASK 3 CHECKLIST",
            "paragraphs": [
                "Task 3 unfolds as a multi-part real-world story (urban transit, vaccine cold-chains, coastal flood defences, solar microgrids). Lock in **Level `7\u20138` on Criterion D** (*Applying Mathematics in Real-Life Contexts*) with four habits:\n"
                "1. **Identify Relevant Elements:** List variables, parameters, units, and constraints before computing.\n"
                "2. **Justify Degree of Accuracy:** Contrast raw decimal output (`14.23 buses` or `$4812.664`) against real-life context (*'Round UP to `15` buses so the last `0.23` busload of students is not stranded; nearest `$100` because electricity tariffs fluctuate \u00b15%'*).\n"
                "3. **Evaluate Real-Life Sense:** Flag unrealistic long-run behaviour (e.g., *'`P(t) = 50(1.4)^t` predicts `44,000` app users in Year `22` inside a school of `900` students—impossible!'*).\n"
                "4. **Propose Concrete Mathematical Refinements:** Suggest upgrading linear/exponential models to **piecewise, periodic sinusoidal (`Ch 8`), or logistic carrying-capacity (`K / (1 + Ae^{-rt})`)** models!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.eassess_panel(
                    c, x, y, w, h,
                    title="CRITERION C ON-SCREEN EQUATION EDITOR DISCIPLINE",
                    left_fn=D.linear_graph, left_kw=dict(xlim=(0, 8), ylim=(0, 12), lines=((1.2, 2.0, "Model 1"),), shade_region=[(0, 0), (8, 0), (8, 11.6), (0, 2)]),
                    notes=("Write 2.4 \u00d7 10^-5 (NOT 2.4E-5!)", "Use \u2248 for rounded values", "Define every variable + unit"),
                ),
                "h": 62,
                "cap": "On-screen Criterion C essentials: proper equation-editor notation, defined variables, and units on conclusions.",
            },
        },
        {
            "num": "17.4",
            "title": "Criterion C Digital Exam Craft & Your IB Diploma (`AA` vs `AI`) Bridge",
            "Badge": "CRITERION C  \u2666  DIPLOMA BRIDGE  \u2666  AA & AI PATHWAYS",
            "paragraphs": [
                "**On-Screen Criterion C Rules:** Use the built-in equation editor for fractions, powers, roots, `\u03c0`, and `\u2248`; **NEVER type calculator shorthand** (`2.4E-5`, `sqrt(x)`, `*`, `^`, or `sin^-1` without argument); keep unrounded values in memory and round **only at the final line**!\n"
                "**Choosing Your IB Diploma Mathematics Course:**\n"
                "\u2022 **Mathematics: Analysis and Approaches (`AA SL` / `AA HL`):** Built for lovers of **deductive proof, exact surd/log/trig algebra, identities, and deep calculus** (`engineering, physics, pure math, theoretical CS, quantitative economics`). **MYP 5 `[EXTENDED]`** gives direct preparation for **`AA HL`**!\n"
                "\u2022 **Mathematics: Applications and Interpretation (`AI SL` / `AI HL`):** Built for lovers of **technology-rich modelling, bivariate/normal/chi-squared statistics, matrices, Voronoi geometry, and graph algorithms** (`biology, medicine, psychology, business, architecture, data science`). **MYP 5 Standard** leads smoothly to **`AI SL`** (or `AA SL` with strong algebra); **MYP 5 `[EXTENDED]`** also unlocks **`AI HL`** (`matrices Ch 13 + networks Sec 17.5 + calculus Ch 16`)!",
            ],
        },
        {
            "num": "17.5",
            "title": "`[EXTENDED]` Networks, Weighted Shortest Paths & Minimum Spanning Trees (`eAssessment`)",
            "crit": "A, C, D",
            "paragraphs": [
                "The IB MYP **`[EXTENDED]` Thinking with Models** syllabus includes **network graph theory** (`nodes/vertices V`, `edges/arcs E`, `vertex degree`, and `weighted pathways`):  \n"
                "\u2022 **Handshaking Lemma & Eulerian Trails:** `\u03a3 deg(v) = 2|E|`; a connected network can be traversed crossing every edge **exactly once** iff it has **`0` odd-degree vertices (`Eulerian circuit`)** or **`2` odd-degree vertices (`Eulerian trail`)**!\n"
                "\u2022 **Shortest Path (`Dijkstra's Principle`):** Relax cumulative path weights systematically from source `A` to destination `Z` (`never assume fewest edges = shortest weighted cost!`).\n"
                "\u2022 **Minimum Spanning Tree (`Kruskal's / Prim's Greedy Algorithm`):** Connect all `n` vertices using **`n - 1` edges** of minimum total weight **without forming any closed cycle**!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "`[EXTENDED]` Network Shortest Path & Minimum Spanning Tree (`MST`) Optimization",
            "problem": "Four solar microgrid hubs `A, B, C, D` have trenching costs (`$k`): `AB = 4, AC = 7, BC = 2, BD = 6, CD = 3`. Find (a) the minimum-cost cable route from `A` to `D` and (b) the Minimum Spanning Tree cost connecting all `4` hubs.",
            "steps": [
                ("Compare all `A \u2192 D` paths (`watch indirect A-B-C-D`!)", "(a) `A-B-D = 4+6 = 10`; `A-C-D = 7+3 = 10`; **`A-B-C-D = 4 + 2 + 3 = 9`** (`$9k` — `3` short edges beat both `2`-edge paths!)"),
                ("Run Kruskal (`n - 1 = 3` cheapest cycle-free edges)", "(b) Sort edges: `BC(2) \u2713`, `CD(3) \u2713`, `AB(4) \u2713` (`3 edges, 0 cycles!`) `\u21d2 MST = 2 + 3 + 4 = $9k`!"),
            ],
            "answer": "(a) Shortest path `A \u2192 B \u2192 C \u2192 D` costs `$9k`; (b) `MST` costs `$9k`",
            "check": "Greedy Kruskal never creates a triangle cycle and connects `4` hubs with `4 - 1 = 3` edges \u2713!",
        },
        {
            "title": "Full eAssessment Task 2 Walkthrough (`Predict \u2192 Rule \u2192 Verify \u2192 Justify`)",
            "problem": "Hexagonal solar tiles in Stage `n` (`n = 1, 2, 3, 4`) use `P_n = 6, 16, 30, 48` perimeter struts. Predict `P_5`, derive `P_n`, verify at `n = 5`, and justify structurally.",
            "steps": [
                ("Compute `1`st diffs (`10, 14, 18`) & `2`nd diffs (`4, 4` \u21d2 `2a = 4 \u21d2 a = 2`!)", "Predict `P_5 = 48 + 22 = 70`. Subtract `2n^2` (`2, 8, 18, 32`) from `P_n`: `4, 8, 12, 16 = 4n` \u21d2 **`P_n = 2n^2 + 4n`** (`n \u2208 \u2124^+`)"),
                ("Verify on `n = 5` & Justify (`Level 7\u20138`)", "Formula: `2(5)^2 + 4(5) = 50 + 20 = 70` = independent diff/diagram count \u2713! Structural proof: Stage `n` has `n` rings containing `2n(n + 2) = 2n^2 + 4n` boundary edges across `6` symmetric sectors \u25a0"),
            ],
            "answer": "`P_5 = 70`; `P_n = 2n^2 + 4n` (`verified at n = 5 & structurally justified`)",
            "check": "Notice `n = 1..3` found `2n^2 + 4n`, and **`n = 5`** (`not used in fitting!`) served as the genuine verification!",
        },
        {
            "title": "Task 3 Model Upgrade: Exponential vs Logistic Carrying Capacity!",
            "problem": "Early infection cases on an island of `K = 4000` residents grow as `t = 0 \u2192 40`, `t = 5 \u2192 160` (`days`). Contrast (a) exponential `E(t) = 40(2)^{t/5}` at `t = 40` against (b) `[EXTENDED]` logistic `L(t) = 4000 / (1 + 99 e^{-0.2877 t})` at `t = 40`.",
            "steps": [
                ("Evaluate unbounded exponential at `t = 40` (`8` doublings)", "(a) `E(40) = 40 \u00d7 2^8 = 10,240` cases—**exceeds the entire island population of `4000` (`invalid`)**!"),
                ("Evaluate logistic S-curve at `t = 40`", "(b) `L(40) = 4000 / (1 + 99 e^{-11.508}) \u2248 3996` residents (`approaches horizontal asymptote K = 4000` realistically!)"),
            ],
            "answer": "(a) `E(40) = 10,240` (`impossible > 4000`); (b) `L(40) \u2248 3996` (`respects finite population K = 4000`)",
            "check": "Comparing unbounded `ab^t` against bounded `K/(1 + Ae^{-rt})` is a textbook Task 3 Level `8` move!",
        },
        {
            "title": "Personal Project Acoustic Studio Design (`Logs + Regression + Optimization`)",
            "problem": "A student's Personal Project foam thickness `x` (`cm`) reduces reverberation according to `R(x) = 1.8 e^{-0.35 x} + 0.25` (`seconds`). Find minimum thickness `x` (`nearest 0.5 cm` panel sold) so `R(x) \u2264 0.50 s`.",
            "steps": [
                ("Isolate exponential & take `ln`", "`1.8 e^{-0.35 x} \u2264 0.25 \u21d2 e^{-0.35 x} \u2264 5/36 \u21d2 -0.35 x \u2264 ln(5/36)`"),
                ("Divide by `-0.35` (`flip \u2264 to \u2265!`) & round in context", "`x \u2265 -ln(5/36) / 0.35 \u2248 5.64 cm \u21d2` purchase **`6.0 cm`** panels (`5.5 cm` leaves `R \u2248 0.51 s > 0.50 s`!)"),
            ],
            "answer": "`6.0 cm` panels (`rounded UP to next manufactured 0.5 cm thickness`)",
            "check": "Contextual rounding to available commercial stock (`0.5 cm` increments) earns full Criterion D accuracy marks!",
        },
        {
            "title": "Task 1 Multi-Branch Synthesis: Vectors + Trigonometry + Exact Area",
            "problem": "Vertices `O(0, 0)`, `A(6, 2)`, and `B(2, 5)` form `\u25b3OAB`. Find exact `Area(\u25b3OAB)` in TWO independent ways: (a) `[EXTENDED]` determinant `|(1/2) det([OA, OB])|` and (b) dot product `cos \u03b8` + `(1/2)|OA||OB|sin \u03b8`!",
            "steps": [
                ("(a) Matrix determinant shortcut (`Ch 9`)", "`(1/2)|6(5) - 2(2)| = (1/2)|30 - 4| = 13` square units!"),
                ("(b) Vector trig verification (`Ch 8 & 9`)", "`|OA|=\u221a40, |OB|=\u221a29, OA\u00b7OB = 22 \u21d2 cos \u03b8 = 22/\u221a1160 \u21d2 sin \u03b8 = \u221a(1 - 484/1160) = 26/\u221a1160 \u21d2 Area = (1/2)\u221a1160(26/\u221a1160) = 13` \u2713!"),
            ],
            "answer": "`Area = 13` square units",
            "check": "Cross-checking an answer via two independent branches guarantees `100%` confidence under exam pressure!",
        },
        {
            "title": "Criterion C Makeover: Turning a `Level 3` Response Into `Level 8`!",
            "problem": "Upgrade messy student screen work `'1200*1.045^t = 2000 -> t = 11.6 = 11 yrs'` into a `Level 8` Criterion C & D communication.",
            "steps": [
                ("Define variables, use `=` vs `\u2248`, show `ln` step", "Let `t` be time in years after `2027` and `P(t)` the fund balance (`USD`): `1200(1.045)^t = 2000 \u21d2 1.045^t = 5/3 \u21d2 t = ln(5/3) / ln(1.045) \u2248 11.60` years."),
                ("State contextual conclusion", "If interest is credited annually at year-end, the balance first exceeds `$2000` at the end of **Year `12`** (`P(11) \u2248 $1947.42 < $2000`, `P(12) \u2248 $2035.06`)."),
            ],
            "answer": "Defined `(t, P)`, exact `ln` step, `\u2248`, and year-end contextual check (`Year 12`)",
            "check": "Every single Criterion C strand (`language, representation, lines of reasoning`) is visibly satisfied!",
        },
        {
            "title": "120-Minute On-Screen Pacing & Recovery Allocation",
            "problem": "An on-screen eAssessment awards `100` marks in `120` minutes (`Task 1: 50 m`, `Task 2: 25 m`, `Task 3: 25 m`). Allocate target timestamps with a `10`-minute final audit buffer.",
            "steps": [
                ("Reserve `10 min` buffer \u2192 `110 min / 100 marks = 1.1 min/mark`", "Task 1 (`50 m`): `0:00 \u2192 0:55`; Task 2 (`25 m`): `0:55 \u2192 1:23` (`28 min`); Task 3 (`25 m`): `1:23 \u2192 1:50` (`27 min`); Audit: `1:50 \u2192 2:00`!"),
                ("Never let Task 1 steal Task 3's final `15` minutes!", "Task 3's concluding Criterion D reflection marks (`accuracy + limitations`) are often the highest-yield `6\u20138` marks on the entire exam!"),
            ],
            "answer": "`0:55` finish Task 1, `1:23` finish Task 2, `1:50` finish Task 3, `10 min` notation/mode audit",
            "check": "Stick to the `0:55` and `1:23` checkpoints religiously so Task 3 always gets full daylight!",
        },
    ],
    "mispractices": [
        {"title": "Typing Calculator `E` Notation (`3.2E-4`) on Screen!", "work": "Copied `3.2E-4` directly from calculator display.", "prompt": "IB examiners penalise calculator syntax under Criterion C (`Mathematical Language`)!", "fix": "Always write **`3.2 \u00d7 10^{-4}`** using the equation editor."},
        {"title": "Verifying a Task 2 Rule Using `n = 1` (`Which You Used to Find c`)!", "work": "Derived `u_n = 2n^2 + 4n` from `n = 1, 2, 3` and 'verified' at `n = 2`!", "prompt": "Testing a fitted point only checks arithmetic, NOT predictive validity!", "fix": "Verify on an **unseen stage** (`n = 4` or `n = 5`) against an independent diagram/difference count."},
        {"title": "Confusing 'Verify' (`Test One New Case`) With 'Justify / Prove' (`All n`)!", "work": "Tested `n = 5` and `n = 6` under the 'Justify your general rule' prompt.", "fix": "**Verify** = concrete unseen `n`; **Justify/Prove** = general algebraic/geometric structure for **every** `n`."},
        {"title": "Writing Generic 'Human Calculation Error' as a Task 3 Model Limitation!", "work": "'The model might fail if someone types the wrong number.'", "prompt": "Pressing a wrong key is an *operator mistake*, NOT a limitation of the mathematical model!", "fix": "Critique **model assumptions** (`constant growth rate, ignoring carrying capacity, seasonal cycles, friction, tax brackets`)."},
        {"title": "Spending `80` Minutes on Task 1 and Leaving Task 3 Blank!", "work": "Chased `2` hard algebra marks in Task 1 and forfeited `20` accessible Criterion D marks in Task 3!", "fix": "Move to Task 2 at `0:55` and Task 3 at `1:23`—you can return in the final `10`-minute buffer."},
        {"title": "Writing Chains of False Equalities (`4x = 12 = x = 3` or `sin 30\u00b0 = 0.5 \u00d7 8 = 4`)!", "work": "Used `=` as a 'next step' arrow (`0.5 \u2260 4`!).", "fix": "Use `\u21d2` (`implies`) or start a new line for each new equation."},
        {"title": "Leaving Variables Unspecified in Task 2 & Task 3 (`y = 45 + 4x`)!", "work": "Never stated whether `x` is hours, minutes, or days, or what `x = 0` represents!", "fix": "Begin every model with *'Let `t` be time in hours since 00:00 and `h(t)` depth in metres\u2026'*."},
        {"title": "Rounding Intermediate Values Early in Multi-Part Tasks!", "work": "Used rounded `k = 0.12` from part (a) in part (c), drifting `8%` off the mark scheme!", "fix": "Always carry full `6+ s.f.` / exact `ln` expressions forward into subsequent sub-parts."},
    ],
    "challenge_spotlight": {
        "title": "Series Finale Synthesis: Proving Logistic Inflection Occurs at Exactly Half Carrying Capacity `P = K / 2`!",
        "problem": "`[EXTENDED]` For logistic growth `P(t) = K / (1 + A e^{-rt})`, its rate of growth obeys `dP/dt = (r / K) P (K - P)` (`quadratic in P`!). Without heavy quotient differentiation, find the population `P` at which growth `dP/dt` is **FASTEST**!",
        "hint": "`f(P) = (r/K) P(K - P)` is a downward-opening parabola with roots at `P = 0` and `P = K`—where is its vertex?!",
        "solution_outline": "By parabola symmetry (`MYP 4 Ch 4`) OR differentiating `d/dP[P(K - P)] = K - 2P = 0` (`MYP 5 Ch 12`), maximum growth rate `rK / 4` occurs at **`P = K / 2`**—exactly halfway to carrying capacity!",
    },
    "applications_title": "MYP Personal Project Showcase, Digital eAssessment Simulation & IB Diploma (`AA / AI`) University Pathways",
    "idu": ("All MYP Subject Groups (Personal Project Exhibition & Diploma Core `TOK` Preview)", "Asking the Theory of Knowledge question: *'Why do abstract axioms invented in pure mathematics (`e, \u03c0, matrices, derivatives`) predict physical reality with unreasonable effectiveness?'*"),
    "service": "Mentoring MYP 3 & MYP 4 students on Community Project data analysis and hosting peer eAssessment workshops.",
    "rubrics": default_rubrics(13, "Personal Project Mathematical Modelling & Full Task 1–3 eAssessment"),
    "summary": [
        "Personal Project excellence pairs **measurable quantitative Planning criteria** with **mathematical ATL modelling** and **honest statistical Reflection**.",
        "eAssessment Task 2 (`Crit B & C`): `Complete Table \u2192 Describe Pattern \u2192 Explicit Rule (define vars) \u2192 Verify on NEW n \u2192 Justify/Prove generally`.",
        "eAssessment Task 3 (`Crit D & C`): `Identify Vars \u2192 Build Model \u2192 Justify Accuracy \u2192 Evaluate Real-Life Sense & Critique Assumptions (propose logistic/periodic upgrades)`.",
        "IB DP Bridge: **`AA SL/HL`** emphasises proof, algebra & calculus; **`AI SL/HL`** emphasises modelling, statistics, matrices & technology.",
    ],
    "glossary": [
        ("MYP Personal Project", "Culminating Year 5 independent inquiry assessed on Planning, Applying Skills, and Reflecting."),
        ("On-screen eAssessment", "`2`-hour digital IB MYP examination organised into Task 1 (`A/C`), Task 2 (`B/C`), and Task 3 (`D/C`)."),
        ("Carrying capacity `K`", "Upper horizontal asymptote `lim_{t\u2192\u221e} P(t) = K` of a bounded logistic growth system."),
        ("Verification vs proof", "Checking one unseen concrete case `n = k` vs establishing universal validity for all `n \u2208 \u2124^+`."),
    ],
    "reflections": [
        "Looking back from *MYP Mathematics 1* Chapter 1 (`Number Systems, Place Value, Scales and Time`) to *MYP Mathematics 5* Chapter 17 (`The MYP Personal Project & On-Screen eAssessment Mastery`), which mathematical idea changed how you see the world most?",
        "Which real-world passion will you quantify in your **MYP Personal Project**?",
        "Which IB Diploma pathway—**`AA SL`**, **`AA HL`**, **`AI SL`**, or **`AI HL`**—best matches your curiosity and future goals?",
        "Congratulations on completing all `63` chapters of the **MYP Mathematics 1\u20135 (2027 Flagship Edition)** series! Carry curiosity, rigour, and intellectual honesty into the IB Diploma and beyond!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
