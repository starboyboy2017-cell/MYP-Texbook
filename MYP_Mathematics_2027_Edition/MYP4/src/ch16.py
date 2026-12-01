"""MYP Mathematics 4 — Chapter 16: The MYP Community Project: Sampling, Optimization and Sustainable Action."""
import diagrams as D
from qgen_myp4 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 16,
    "branch": "Statistics and Probability",
    "unit_title": "Capstone Synthesis: Investigating Needs, Optimizing Resources & Measuring Impact",
    "title": "The MYP Community Project: Sampling, Optimization and Sustainable Action",
    "kicker": "INTEGRATED CAPSTONE  \u00b7  COMMUNITY PROJECT  \u00b7  STANDARD & [EXTENDED]",
    "key_concept": "Form",
    "related_concepts": "Models, Validity, Approximation",
    "global_context": "Globalization and sustainability",
    "exploration": "data-driven decision-making",
    "soi": "Structuring Year 4 Community Projects with unbiased sampling models, constrained optimization forms, and honest approximations grounds sustainable action in data-driven validity.",
    "factual": "How do stratified needs surveys, linear feasible regions, 3D capacity/cost approximations, and pre/post IQR comparisons guide a Community Project?",
    "conceptual": "Why must the optimal cost or impact of a linear resource model always occur at a corner vertex of the feasible constraint form?",
    "debatable": "When community evidence and volunteer intuition disagree, to what extent should data-driven decision-making override human judgment?",
    "concept_link": "Combining feasible-region **forms**, cost **approximations**, and evaluation **models** gives community service transparent Criterion D **validity**.",
    "gc_link": "Through **Globalization and sustainability** (*data-driven decision-making*), students design, budget, and audit measurable sustainable impact in their own communities.",
    "criteria": "A, B, C, D",
    "atl_focus": "Collaboration, Research (ethical primary data collection) & Reflective critique (Criterion D)",
    "intro": (
        "In IB MYP Schools running a 3- or 4-year programme (or preparing for the Year 5 Personal Project), the "
        "**MYP Community Project** challenges student teams to **investigate** a genuine community need, **plan** "
        "sustainable action, **take action**, and **reflect** on impact. Chapter 16 synthesises the entire *MYP "
        "Mathematics 4* toolkit—**stratified needs surveys (`Ch 11`)**, **break-even & payback finance (`Ch 2`)**, "
        "**cistern & garden mensuration (`Ch 10`)**, **`[EXTENDED]` quadratic area/revenue optimization (`Ch 4`)**, "
        "and **network routing (`Ch 13`)**—into a complete mathematical playbook for high-impact service!"
    ),
    "objectives": [
        "**Investigating:** Design an unbiased **stratified needs-assessment survey** and establish quantitative baseline metrics.",
        "**Planning:** Build **linear break-even budgets**, **LED/solar payback schedules**, and **3D rainwater/compost capacities** (`1 m^3 = 1000 L`).",
        "**`[EXTENDED]` Optimizing:** Maximise enclosed garden areas (`L + 2W = F`), fundraising revenues, and minimum-pipe irrigation networks (`MST`).",
        "**Reflecting:** Evaluate post-action percentage reductions, confidence/error bounds, and real-world model limitations (Criterion D Level 7–8!).",
    ],
    "prior": "Synthesis of MYP 4 Chapters 1–15 (Bounds, Finance, Quadratics, Mensuration, Stratified Sampling, Expected Value & Networks)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(0, 8), ylim=(0, 10), lines=((1.25, 0, "Fundraising Revenue"), (0.45, 2.4, "Total Cost"))),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Why Guesswork Wastes Charity Funds—Whereas `15` Minutes of Maths Doubles Impact!",
        "intro": "A student team has `40 m` of wire mesh to fence a rectangular vegetable garden against a long brick school wall (`wall forms one side, mesh forms L + 2W = 40`).",
        "steps": [
            "Trial 1: make it long and skinny (`W = 4 m, L = 32 m`) \u2192 `Area = 128 m^2`.",
            "Trial 2: make it a square (`W = 13.33 m, L = 13.33 m`) \u2192 `Area = 177.8 m^2` (better, because `4`-wall squares win in an open field—**WAIT: can we beat a square when ONE side is a free brick wall?!**).",
            "Write `A(W) = W(40 - 2W) = -2(W - 10)^2 + 200`! At **`W = 10 m, L = 20 m`**, **`Area = 200 m^2`**—`56%` more food grown with the **exact same `40 m` roll of wire**!",
        ],
        "conjecture": "Against an existing wall (`L + 2W = F`), optimal dimensions satisfy **`L = 2W`** (`width = F/4, length = F/2, max area = F^2/8`)—mathematics turns fixed resources into extra community food!",
    },
    "sections": [
        {
            "num": "16.1",
            "title": "Phase 1 (Investigating): Stratified Needs Surveys & Baseline Metrics",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  ETHICAL RESEARCH",
            "paragraphs": [
                "Strong Community Project proposals never state *'Everyone thinks the park needs benches'*—they present **stratified baseline data**! Define your sampling frame (`residents, students, shopkeepers, seniors`), compute proportional strata `n_i = (N_i/N)n`, pre-test neutral non-leading questions (`avoid 'Don't you agree that\u2026?'`!), and record a **quantitative pre-intervention baseline** (e.g., `420 kg/week` cafeteria waste, `SD/IQR` across `10` days).",
            ],
            "key_terms": [
                ("Break-even point", "Output `q_{BE} = F / (p - v)` where total revenue `p q` equals fixed + variable cost `F + v q`."),
                ("Payback period", "Time `T = Initial Capital / Net Periodic Saving` required to recoup an investment."),
            ],
        },
        {
            "num": "16.2",
            "title": "Phase 2 (Planning): Break-Even Budgets, Payback & `1 m^3 = 1000 L` Cisterns",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  RESOURCE PLANNING",
            "paragraphs": [
                "Every project budget separates **fixed setup costs `F`** (`screen-printing stencil, permit, tool hire`) from **unit variable cost `v`**: selling at price `p` (`p > v`) gives **unit contribution margin `p - v`** and break-even **`q_{BE} = \u2308F / (p - v)\u2309`**. For rainwater harvesting off roof plan area `A_{roof} (m^2)` with rainfall `R (mm)`: **`1 mm` of rain on `1 m^2` equals EXACTLY `1 Litre`** (`0.001 m \u00d7 1 m^2 = 0.001 m^3 = 1 L`!)—multiply by runoff coefficient `\u03b7 \u2248 0.85`!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.mensuration_shape(c, x, y, w, h, kind="cylinder", dims=("r = 1.2 m", "h = 2.5 m")),
                "h": 58,
                "cap": "Rainwater cistern sizing: V = \u03c0(1.2)\u00b2(2.5) \u2248 11.31 m\u00b3 = 11,310 litres.",
            },
        },
        {
            "num": "16.3",
            "title": "`[EXTENDED]` Phase 3 (Optimizing): Quadratic Enclosures & Pipe/Sweep Networks",
            "Badge": "CRITERION B, D  \u2666  VALIDITY  \u2666  [EXTENDED]",
            "paragraphs": [
                "Combine completing-the-square optimization (`garden fencing L + 2W = F`, `parallel-divider beds L + 3W = F`, `workshop ticket pricing`) with Kruskal's **Minimum Spanning Tree** (`minimising PVC drip-irrigation trenching between raised beds`) and **bounds propagation** (`ordering +5\u201310% contingency above UB` so volunteers never run out of paint!).",
            ],
        },
        {
            "num": "16.4",
            "title": "Phase 4 (Reflecting): Evaluating Impact & Criterion D Level `7–8` Critique",
            "Badge": "CRITERION C, D  \u2666  REFLECTION  \u2666  AUTHENTIC CRITIQUE",
            "paragraphs": [
                "To earn **Level `7\u20138` on Criterion D** (*Applying Mathematics in Real-Life Contexts*), go beyond bare numbers:\n"
                "1. **Justify degree of accuracy** (`why you rounded bags UP to an integer, cisterns to nearest 10 L, money to 2 d.p.`).\n"
                "2. **Justify whether the solution makes sense** in the real-life context (`can 3 volunteers actually sell 600 totebags in 1 lunch hour?!`).\n"
                "3. **Critique model assumptions** (`linear demand ignores saturation; simple payback ignores discount rates & bulb replacement; annual rainfall ignores 3-month dry-season droughts`!).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Roof Rainwater Harvesting & Cistern Sizing (`1 mm \u00d7 1 m^2 = 1 L`!)",
            "problem": "A school gymnasium roof has horizontal footprint `25 m \u00d7 16 m` (`400 m^2`) with gutter collection efficiency `\u03b7 = 0.85`. `(a)` How many litres are captured during a `30 mm` storm? `(b)` What minimum height `h` (`2` d.p.) must a cylindrical tank of radius `1.5 m` have to store that single storm?",
            "steps": [
                ("Part (a) `V_L = 400 m^2 \u00d7 30 mm \u00d7 0.85`", "`12,000 \u00d7 0.85 = 10,200 L = 10.2 m^3`"),
                ("Part (b) solve `\u03c0(1.5^2) h = 10.2`", "`h = 10.2 / (2.25\u03c0) \u2248 1.44 m`"),
            ],
            "answer": "`(a) 10,200 L`, `(b) h = 1.44 m`",
            "check": "Dimensional gem: `1 mm = 10^{-3} m` and `1 m^3 = 10^3 L` cancel `10^{-3} \u00d7 10^3 = 1`!",
        },
        {
            "title": "Charity Event Break-Even & Target Surplus",
            "problem": "Hiring a solar cinema projector costs `$210` fixed, plus `$1.50` popcorn cost per attendee. Tickets (with popcorn) sell for `$6.00`. `(a)` Find the minimum integer attendees to **break even**. `(b)` How many attendees are needed to raise at least `$450` for library books?",
            "steps": [
                ("Unit contribution `$6.00 - $1.50 = $4.50`", "Break-even: `210 / 4.50 = 46.67 \u2192` **`47` attendees** (`round UP`!)"),
                ("Target surplus `(4.50 n - 210 \u2265 450)`", "`4.50 n \u2265 660 \u21d2 n \u2265 146.67 \u2192` **`147` attendees**"),
            ],
            "answer": "`(a) 47` attendees, `(b) 147` attendees",
            "check": "At `46` attendees: `46(4.50) - 210 = -$3.00` (`still a loss`!); at `47`: `+$1.50` \u2713!",
        },
        {
            "title": "`[EXTENDED]` Three-Compartment Compost/Garden Enclosure (`L + 4W = F`!)",
            "problem": "Using `48 m` of timber edging against a straight shed wall (`no edging needed on wall side`), a team builds `3` side-by-side rectangular beds (`1` outer front `L` + **`4` perpendicular dividers `W`** \u21d2 `L + 4W = 48`). Find `W, L,` and maximum total bed area!",
            "steps": [
                ("Express `A(W) = W(48 - 4W) = -4W^2 + 48W`", "Complete square: `-4(W^2 - 12W) = -4(W - 6)^2 + 144`"),
                ("Read vertex at `W = 6`", "`W = 6 m`, `L = 48 - 24 = 24 m` (`three 8 m \u00d7 6 m beds`), Max Area `= 144 m^2`!"),
            ],
            "answer": "`W = 6 m, L = 24 m`, Maximum Area `= 144 m^2`",
            "check": "Notice the universal symmetry law: **total length of `X`-fencing (`L = 24 m`) equals total length of `Y`-fencing (`4W = 24 m`)**!",
        },
        {
            "title": "LED Tube Retrofit Payback vs Compound Electricity Inflation",
            "problem": "Replacing `40` fluorescent classroom tubes with LEDs costs `$960` total and saves `4,000 kWh/year` at `$0.18/kWh`. Find `(a)` the simple payback period (`years`, `2` d.p.) and `(b)` total `5`-year net savings if electricity tariffs rise `5%` p.a. (`Year 1 = $720`).",
            "steps": [
                ("Year-1 saving `4000 \u00d7 0.18 = $720`", "Simple payback `= 960 / 720 = 1.33` years (`16` months!)"),
                ("`5`-year compounding savings (`0..4` powers of `1.05`)", "`720(1 + 1.05 + 1.05^2 + 1.05^3 + 1.05^4) \u2248 720(5.52563) = $3,978.45 \u21d2 Net = 3978.45 - 960 = $3,018.45`!"),
            ],
            "answer": "`(a) 1.33` years (`16` months); `(b) $3,018.45` net `5`-year saving",
            "check": "Previews Geometric Series `S_n` in MYP 5 Chapter 8 \u2713!",
        },
        {
            "title": "Before-and-After Box-Plot Evaluation of a Zero-Waste Campaign",
            "problem": "Daily cafeteria bin weights (`kg`) over `20` days dropped from **Before** (`Med = 64 kg, IQR = 14 kg`) to **After** (`Med = 41.6 kg, IQR = 8 kg`). Compute the percentage reduction in median waste and interpret both changes.",
            "steps": [
                ("Percentage reduction in median", "`(64 - 41.6) / 64 \u00d7 100% = 22.4 / 64 \u00d7 100% = 35.0%` reduction!"),
                ("Contextual spread interpretation", "Lower `IQR` (`8 kg < 14 kg`) shows daily waste also became **much more consistent** across menu days"),
            ],
            "answer": "`35.0%` median waste reduction + `42.9%` tighter daily consistency (`IQR 14 \u2192 8 kg`)",
            "check": "Strong quantitative impact evidence for a Community Project showcase!",
        },
        {
            "title": "Writing a Level `7–8` Criterion D Reflection Critique",
            "problem": "A team uses `V_{rain} = 400 m^2 \u00d7 900 mm/yr \u00d7 0.85 = 306,000 L/yr` to claim a tiny `2,000 L` tank can supply `800 L/day` (`292,000 L/yr`) to a school garden year-round without tap water! Identify the **fatal real-world flaw** in their model.",
            "steps": [
                ("Compare **annual totals** vs **daily overflow & dry spells**!", "A `30 mm` storm dumps `10,200 L` in `2` hours—**`8,200 L` overflows down the drain** because the `2,000 L` tank is full! Meanwhile a `10`-day dry spell needs `8,000 L > 2,000 L` (`runs dry on Day 3`!)!"),
            ],
            "answer": "Annual averages hide storm overflow (`tank cap 2,000 L`) and dry-season deficits; daily mass-balance `S_{t+1} = min(2000, max(0, S_t + In_t - Out_t))` is required!",
            "check": "THAT is exact Level `8` Criterion D thinking!",
        },
    ],
    "mispractices": [
        {"title": "Rounding Break-Even Attendees `46.2` DOWN to `46`!", "work": "Student rounded exact break-even `46.2 \u2192 46`.", "prompt": "At `46` tickets when exact break-even is `46.2`, are you in profit or **still losing money**?!", "fix": "To cover costs, **ALWAYS round UP (`\u2308q_{BE}\u2309 = 47`)**, even from `46.01`!"},
        {"title": "Converting `11.31 m^3` to Litres by Multiplying by `100` Instead of `1,000`!", "work": "`1 m = 100 cm`, so `11.31 m^3 = 1,131 L` (`10\u00d7` error!).", "prompt": "`1 m^3 = 100^3 cm^3 = 1,000,000 cm^3 = 1,000 L`!", "fix": "**`1 m^3 = 1,000 L`** (`and 1 cm^3 = 1 mL`)."},
        {"title": "Using Slanted Roof Area Instead of Horizontal Plan Footprint `L \u00d7 W` for Vertical Rain!", "work": "Thought steeper `45\u00b0` roof (`\u221a2 \u00d7` larger tiles) catches `\u221a2 \u00d7` more vertical rain!", "prompt": "Vertical rain falls across the **horizontal sky opening (`plan projection L \u00d7 W`)**!", "fix": "Vertical rainfall catchment depends on **horizontal footprint**, NOT roof pitch!"},
        {"title": "Asking Leading Survey Questions (`'How Badly Do We Need More Bike Racks?'`)", "work": "Reported `94%` support from a biased prompt.", "prompt": "Neutral wording lets respondents disagree freely!", "fix": "Use neutral Likert scales (*'Rate current bike-parking adequacy from 1 to 5'*)."},
        {"title": "Using `2W + 2L = 40` When One Side Is Already a Brick Wall!", "work": "Wasted wire mesh along the brick wall (`gave 10 \u00d7 10 = 100 m^2` instead of `10 \u00d7 20 = 200 m^2`!).", "prompt": "Draw the wall and count ONLY the **fenced** sides!", "fix": "`3` sides fenced \u21d2 `L + 2W = 40` (`doubles the area`!)."},
        {"title": "Writing Vague Criterion D Reflections (`'Humans Might Make Calculation Mistakes'`!)", "work": "Listed 'human calculator error' as a mathematical model limitation.", "prompt": "IB examiners award **`0` marks** for 'human error'!", "fix": "Critique **mathematical model assumptions** (`constant demand, uniform rainfall, zero evaporation, constant inflation`)!"},
        {"title": "Equating Annual Mean Supply `> ` Annual Demand With `100%` Reliability", "work": "Ignored tank capacity cap (`overflow`) and seasonal clustering.", "fix": "Simulate monthly/daily storage recurrence `S_{t+1}`."},
        {"title": "Ordering Exact Theoretical Paint Area With `0%` Waste/Porosity Margin", "work": "Ran out of mural primer with `15%` wall unfinished.", "fix": "Apply upper-bound + `10%` absorption contingency (`round UP to whole tins`)."},
    ],
    "challenge_spotlight": {
        "title": "Universal Fencing Theorem: Why Does `Total X-Fence = Total Y-Fence` ALWAYS Maximise Rectangular Area?!",
        "problem": "Whether you have `4` sides (`2L + 2W = F`), `3` sides against a wall (`L + 2W = F`), or `k` parallel compartments (`aL + bW = F` for ANY positive constants `a, b`), prove that `Area = L \u00d7 W` is ALWAYS maximised when **`aL = bW = F / 2`** (`exactly half the fencing runs lengthwise and half runs widthwise`)!",
        "hint": "Maximise `(aL)(bW)` given `aL + bW = F` (`completed square or AM–GM from Ch 7`!)!",
        "solution_outline": "`a b LW = (aL)(F - aL) = -(aL - F/2)^2 + F^2/4`, peaking at **`aL = F/2 = bW`** (`max area F^2 / (4ab)`)! Check every case: `2L=2W \u21d2 L=W`; `L=2W`; `L=4W`—one theorem solves them all!",
    },
    "applications_title": "MYP Community Project Showcase: Urban Rainwater Harvesting, Zero-Waste Audits, Solar Retrofits & Social Enterprise",
    "idu": ("All MYP Subject Groups (Service as Action & Community Project)", "Providing rigorous quantitative inquiry, optimization, and impact verification across environmental, health, and educational service projects."),
    "service": "Direct Capstone Guide for planning, executing, and presenting the IB MYP Community Project!",
    "rubrics": default_rubrics(14, "Complete Community Project Mathematical Portfolio"),
    "summary": [
        "**Investigate:** Stratified random sampling `n_i = (N_i/N)n` + neutral wording + baseline median/`IQR`.",
        "**Plan:** Break-even `q_{BE} = \u2308F / (p - v)\u2309`; Rainwater `V_L = A_{plan}(m^2) \u00d7 R(mm) \u00d7 \u03b7` (`1 m^3 = 1,000 L`).",
        "**`[EXTENDED]` Optimize:** General fencing `aL + bW = F` peaks at `aL = bW = F/2`; pipe/cable layout via Kruskal `MST`.",
        "**Reflect (Criterion D `7\u20138`):** Justify precision, contextual realism, and **mathematical model assumptions** (never 'human error').",
    ],
    "glossary": [
        ("Contribution margin", "Unit selling price minus unit variable cost (`p - v`)."),
        ("Runoff coefficient (`\u03b7`)", "Fraction of incident rainfall captured after evaporation/splash losses."),
        ("Mass-balance recurrence", "`S_{t+1} = min(C_{max}, max(0, S_t + In_t - Out_t))` tracking finite storage."),
        ("Model limitation", "Simplifying mathematical assumption (e.g., constant rate) that diverges from reality."),
    ],
    "reflections": [
        "Which real need in your local community (`Porto-Novo, Zurich, Nairobi, or your school!`) could your team transform using this chapter's toolkit?",
        "Why do IB examiners love a thoughtful critique of overflow/seasonality (`Worked Example 6`) infinitely more than 'we might press the wrong calculator button'?",
        "How did `aL = bW = F/2` unify every rectangular fencing problem in a single stroke of algebra?",
        "Congratulations on completing all `14` chapters of ***MYP Mathematics 4***! Onward to ***MYP Mathematics 5***—the pinnacle of the series!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
