"""MYP Mathematics 3 — Chapter 15: The MYP Community Project: Needs-Assessment Surveys, Budgeting and Impact Evaluation."""
import diagrams as D
from qgen_myp3 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 15,
    "branch": "Statistics and Probability",
    "unit_title": "Year 3 Community Project Quantitative Toolkit",
    "title": "The MYP Community Project: Needs-Assessment Surveys, Budgeting and Impact Evaluation",
    "kicker": "COMMUNITY PROJECT  \u00b7  YEAR 3 CAPSTONE  \u00b7  SURVEYS, BUDGETS & IMPACT",
    "key_concept": "Form",
    "related_concepts": "Models, Validity, Quantity",
    "global_context": "Fairness and development",
    "exploration": "social entrepreneurs",
    "soi": "Social entrepreneurs combine valid survey quantities, break-even budget forms, and spatial models to turn community empathy into measurable impact.",
    "factual": "How do stratified sample sizes, linear cost-revenue models, 3D material estimates, and pre/post statistical summaries structure an MYP Community Project?",
    "conceptual": "Why must every phase of a community initiative—needs survey, budgeting, physical design, and evaluation—link quantities through explicit mathematical models?",
    "debatable": "Can quantitative models measure the true human value of a community project, or do numbers miss intangible social change?",
    "concept_link": "Structuring project plans in clear algebraic and geometric **form** links measured **quantities** and budget **models** to verifiable evaluation **validity**.",
    "gc_link": "Through **Fairness and development** (*social entrepreneurs*), Year 3 students design sustainable, evidence-backed Community Projects with lasting local benefit.",
    "criteria": "A, B, C, D",
    "atl_focus": "Collaboration, Research (unbiased needs-assessment sampling) & Self-management (process journal timelines)",
    "intro": (
        "In schools where the MYP culminates in Year 3—or launches the **MYP Community Project** across Years 3\u20134—"
        "students investigate a real community need, plan service action, take action, and reflect! Chapter 15 equips "
        "your Community Project **Process Journal** and presentation with **four concrete Year 3 mathematical pillars**: "
        "**(1) unbiased needs-assessment survey sampling**, **(2) fundraising break-even equations & proportional "
        "budgeting**, **(3) 2D/3D geometry & rainwater/garden sizing**, and **(4) before-vs-after statistical impact "
        "evaluation**!"
    ),
    "objectives": [
        "Design an **unbiased needs-assessment survey** (`stratified quotas n_i = (N_i/N)n`, neutral wording) to evidence a genuine community need.",
        "Model **fundraising cost `C(x) = F + vx` and revenue `R(x) = px`** to determine **break-even targets** and contingency buffers.",
        "Apply **Year 3 mensuration, ratios, and trigonometry** to estimate materials, rainwater capacity (`L`), and wheelchair-ramp compliance (`\u2264 4.8\u00b0`).",
        "Quantify **service impact** by comparing pre-action and post-action distributions (`mean/median/IQR`, percentage reduction, and scatter trends).",
    ],
    "prior": "All MYP 3 Branches: Financial Maths (Ch 4), Simultaneous Systems (Ch 7), Trig & 3D Mensuration (Ch 11–12), Statistics & Venns (Ch 1, 13–14)",
    "warmup_diag": lambda c, x, y, w, h: D.bar_chart(c, x, y, w, h, cats=("Wk 1", "Wk 2", "Wk 3", "Wk 4"), vals=(85, 62, 44, 28), y_max=100, y_step=25),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Why 'We Worked Really Hard!' Scores Low—Whereas Quantitative Evidence Scores Top Band!",
        "intro": "Compare two Community Project reflections on reducing single-use plastic bottles at school:",
        "steps": [
            "**Team Vague:** *'We put up posters and lots of students started bringing reusable bottles.'* (Zero baseline, zero measurement!)",
            "**Team Quantitative:** *'A stratified baseline audit (`n = 120` across MYP 1\u20133) found `65%` bought disposable bottles (`~420 bottles/day`). Four weeks after installing `2` chilled refill stations (`break-even cost $360`), follow-up sampling showed `25%` (`-61.5%` drop, saving `~32,000` bottles/school year)!'*",
            "Notice how **every** stage (`Investigating \u2192 Planning \u2192 Taking Action \u2192 Reflecting`) gained credibility from Year 3 maths!",
        ],
        "conjecture": "Quantitative baselines, transparent cost models, and post-action metrics transform well-meaning service into **verifiable community impact**!",
    },
    "sections": [
        {
            "num": "15.1",
            "title": "Stage 1 (`Investigating`): Stratified Needs-Assessment Surveys & Venn Audits",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  INVESTIGATING",
            "paragraphs": [
                "Instead of surveying only your best friends (**convenience bias**!), divide your school or neighbourhood of `N` people into strata (`e.g. MYP 1, MYP 2, MYP 3`) and sample **`n_i = (N_i / N) \u00d7 n`** randomly inside each group! Avoid **leading questions** (*'Don't you agree litter is awful?'*) and use **Venn diagrams (Chapter 1)** to map overlapping community needs.",
            ],
            "key_terms": [
                ("Baseline audit", "Pre-action quantitative measurement against which post-action change is evaluated."),
                ("Break-even point", "Output `x` where total revenue equals total cost `R(x) = C(x)` (`zero loss`)."),
            ],
        },
        {
            "num": "15.2",
            "title": "Stage 2 (`Planning`): Break-Even Fundraising, Contingencies & Timelines",
            "Badge": "CRITERION A, D  \u2666  MODELS  \u2666  PLANNING",
            "paragraphs": [
                "With fixed setup cost `$F`, variable unit cost `$v`, and ticket/item price `$p` (`p > v`), **net surplus `S(x) = (p - v)x - F`**. Setting `S(x) = 0` gives break-even **`x_{BE} = \u2308 F / (p - v) \u2309`** (`always round UP to the next whole item`!). Add a **`10%\u201315%` contingency buffer** (`\u00d7 1.10`) to material budgets so price spikes never stall your project!",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.coord_plane(c, x, y, w, h, xlim=(0, 80), ylim=(0, 400), lines=[(5, 0, "R = 5x", D.GREEN), (2, 120, "C = 120 + 2x", D.TERRA)], pts=[(40, 200, "Break-even x=40")]),
                "h": 62,
                "cap": "Fundraising break-even analysis: R(x) = 5x overtakes C(x) = 120 + 2x at x = 40 items.",
            },
        },
        {
            "num": "15.3",
            "title": "Stage 3 (`Taking Action`): 3D Material Sizing, Rainwater & Accessibility Ramps",
            "Badge": "CRITERION A, D  \u2666  QUANTITY  \u2666  ACTION",
            "paragraphs": [
                "\u2022 **Raised Garden Beds / Compost Bins:** compute volume `V` in `m^3`, multiply by `1,000` for litres of soil, and round **UP** to whole bags!\n"
                "\u2022 **Roof Rainwater Harvesting:** **`Litres collected = Roof Area (m^2) \u00d7 Rainfall (mm) \u00d7 Runoff Coefficient (\u2248 0.85)`**.\n"
                "\u2022 **Wheelchair Accessibility Ramps (Ch 11 Trig):** universal design codes cap gradient at `1 : 12` (`\u03b8 = tan^{-1}(1/12) \u2248 4.76\u00b0`).",
            ],
        },
        {
            "num": "15.4",
            "title": "Stage 4 (`Reflecting`): Pre/Post Impact Evaluation & Honest Limitations",
            "Badge": "CRITERION C, D  \u2666  VALIDITY  \u2666  REFLECTING",
            "paragraphs": [
                "Measure the **same metric** after your action using the **same sampling protocol**: report **percentage change `((Post - Pre)/Pre) \u00d7 100%`**, compare **parallel box plots or bar charts** (`median + IQR`), and reflect honestly on **confounding variables** (e.g., did rainy weather reduce courtyard litter independently of your campaign?).",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Stratified School Needs-Assessment Sample",
            "problem": "A school has `180` MYP 1, `150` MYP 2, and `120` MYP 3 students (`N = 450`). Design a proportional stratified sample of `n = 60` students.",
            "steps": [
                ("Multiply `(N_i / 450) \u00d7 60`", "MYP 1: `(180/450)\u00d760 = 24`; MYP 2: `(150/450)\u00d760 = 20`; MYP 3: `(120/450)\u00d760 = 16`"),
                ("Check total", "`24 + 20 + 16 = 60` \u2713"),
            ],
            "answer": "`24` MYP 1, `20` MYP 2, `16` MYP 3 students (drawn randomly from class lists)",
            "check": "Every year group has exact `60/450 = 2/15` representation \u2713!",
        },
        {
            "title": "Charity Bake-Sale Break-Even & Target Surplus",
            "problem": "Printing posters and hiring stall tables costs `$95` fixed, and ingredients cost `$1.20` per smoothie sold at `$4.00`. How many smoothies must be sold `(a)` to break even and `(b)` to fund `$280` of library books?",
            "steps": [
                ("Contribution margin per smoothie `= $4.00 - $1.20 = $2.80`", "Break-even: `95 / 2.80 \u2248 33.93 \u2192 34` smoothies (**round UP**!)"),
                ("Target `$280` surplus (`need 95 + 280 = $375`)", "`375 / 2.80 \u2248 133.93 \u2192 134` smoothies"),
            ],
            "answer": "`(a) 34` smoothies; `(b) 134` smoothies",
            "check": "`33` smoothies nets `33(2.80) - 95 = -$2.60` (still a loss!); `34` nets `+$0.20` \u2713!",
        },
        {
            "title": "Wheelchair Ramp Compliance Check (`Trigonometry`)",
            "problem": "A community library entrance sits `45 cm` (`0.45 m`) above pavement level. Under a maximum `1 : 12` slope (`\u03b8 \u2264 4.76\u00b0`), find `(a)` the minimum horizontal run `x` and `(b)` the sloped ramp length (`2` d.p.).",
            "steps": [
                ("Horizontal run `x \u2265 12 \u00d7 0.45`", "`x_{min} = 5.40 m`"),
                ("Ramp length via Pythagoras", "`\u221a(5.40^2 + 0.45^2) = \u221a29.3625 \u2248 5.42 m`"),
            ],
            "answer": "`(a) 5.40 m` minimum horizontal run; `(b) 5.42 m` sloped ramp",
            "check": "`tan^{-1}(0.45 / 5.40) = tan^{-1}(1/12) \u2248 4.76\u00b0 \u2264 4.76\u00b0` \u2713!",
        },
        {
            "title": "Sizing a Cylindrical School Garden Rainwater Tank (`Chapter 12 Link`)",
            "problem": "A `60 m^2` greenhouse roof collects `85%` of a `40 mm` rainstorm into a cylindrical tank of radius `0.8 m`. `(a)` How many litres are harvested, and `(b)` what minimum tank height `h` (`2` d.p.) holds the storm?",
            "steps": [
                ("Harvested volume", "`60 \u00d7 40 \u00d7 0.85 = 2,040 L = 2.04 m^3`"),
                ("Solve `\u03c0(0.8^2) h = 2.04`", "`h = 2.04 / (0.64\u03c0) \u2248 1.01 m`"),
            ],
            "answer": "`(a) 2,040 L`, `(b) h = 1.02 m` (rounding up for safety)",
            "check": "`\u03c0(0.64)(1.015) \u2248 2.04 m^3 = 2,040 L` \u2713!",
        },
        {
            "title": "Ordering Compost Bags With `10%` Settling Contingency",
            "problem": "Three raised vegetable beds each measure `2.4 m \u00d7 1.2 m` filled to depth `0.35 m`. Adding `10%` for soil settling, how many `50`-litre bags of compost must be ordered?",
            "steps": [
                ("Total volume `+ 10%` in litres", "`3 \u00d7 (2.4 \u00d7 1.2 \u00d7 0.35) = 3.024 m^3 = 3,024 L \u2192 \u00d7 1.10 = 3,326.4 L`"),
                ("Divide by `50 L/bag` and round UP!", "`3326.4 / 50 = 66.528 \u2192 67` bags"),
            ],
            "answer": "`67` bags of compost",
            "check": "`66` bags (`3,300 L`) leaves the last bed short by `26.4 L`!",
        },
        {
            "title": "Quantifying Pre- vs Post-Campaign Impact",
            "problem": "Cafeteria food waste averaged `42.5 kg/day` (`IQR = 9.0 kg`) before a portion-choice campaign and `27.2 kg/day` (`IQR = 5.4 kg`) over `4` weeks after. Calculate the percentage reduction and interpret both statistics.",
            "steps": [
                ("Percentage reduction", "`((42.5 - 27.2) / 42.5) \u00d7 100% = (15.3 / 42.5) \u00d7 100% = 36.0%` reduction!"),
                ("Interpret spread", "`IQR` dropped from `9.0` to `5.4 kg/day` (`daily waste became both 36% lower AND more consistent`!)"),
            ],
            "answer": "`36.0%` daily reduction (`saving ~2,754 kg` over a `180`-day school year) + tighter daily consistency",
            "check": "Clear, verifiable quantitative reflection ready for the MYP Community Project presentation \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Rounding `33.2` Break-Even Items DOWN to `33`!", "work": "`95 / 2.86 = 33.2 \u2192 33` items.", "prompt": "At `33` items you are STILL losing money!", "fix": "Always **round UP (`\u2308x\u2309 = 34`)** to reach break-even or material needs."},
        {"title": "Surveying Only Your `12` Closest Friends (`Convenience Bias`!)", "work": "Polled lunch-table friends to represent `450` students.", "prompt": "Friends share similar age, hobbies, and habits!", "fix": "Use proportional **stratified random sampling** across year groups."},
        {"title": "Writing Biased Leading Survey Questions!", "work": "'Don't you think our school desperately needs more footballs?'", "prompt": "Leading phrasing artificially inflates 'Yes' answers!", "fix": "Use neutral multiple-option or Likert-scale wording."},
        {"title": "Dividing Change by the NEW Value Instead of the ORIGINAL Baseline!", "work": "`(42.5 - 27.2) / 27.2 = 56.3%` reduction.", "prompt": "Percentage change is ALWAYS relative to the **initial pre-action baseline**!", "fix": "`15.3 / 42.5 = 36.0%`."},
        {"title": "Forgetting Variable Unit Cost `$v` When Computing Profit (`Using p \u00d7 x - F`)!", "work": "Assumed `$4.00` revenue per smoothie was pure profit, forgetting `$1.20` ingredients.", "prompt": "Use contribution margin **`(p - v)`**!", "fix": "`Surplus = (4.00 - 1.20)x - 95`."},
        {"title": "Confusing `m^3` With Litres (`Forgetting \u00d7 1,000`)!", "work": "Ordered `3` litres of soil instead of `3,000` litres for `3 m^3`.", "prompt": "`1 m^3 = 1,000 L`!", "fix": "Convert `m^3 \u00d7 1,000 = L` before dividing by bag size."},
        {"title": "Claiming `100%` Causation Without Discussing Confounding Factors!", "work": "'Litter dropped `40%` purely because of our `3` posters!'", "prompt": "Did exam week, weather, or new bins happen that same week?", "fix": "Discuss external confounders honestly in Criterion D / Reflecting."},
        {"title": "Budgeting Exact Zero-Margin Costs With No Contingency Buffer!", "work": "Raised `$200.00` for `$200.00` estimated timber.", "prompt": "Delivery fees, tax, or `1` split plank will halt construction!", "fix": "Include a `10%\u201315%` contingency reserve."},
    ],
    "challenge_spotlight": {
        "title": "Cost–Effectiveness Ratio: Comparing Two Community Interventions Fairly!",
        "problem": "Intervention A (`LED corridor sensors`) costs `$480` and saves `1,600 kWh/yr`. Intervention B (`solar floodlight`) costs `$750` and saves `2,100 kWh/yr`. With a `$1,000` grant (`can fund only ONE`), which gives higher **`kWh` saved per dollar**—and which saves more total `kWh`?",
        "hint": "Compare unit efficiency `1600 / 480 = 3.33 kWh/$` (`can you install TWO of Intervention A for $960 \u2264 $1,000`?!)!",
        "solution_outline": "**Two** units of Intervention A cost **`$960 \u2264 $1,000`** and save **`3,200 kWh/yr`**—beating `1` unit of B (`2,100 kWh/yr`) by **`+52%`**! Integer budget optimisation in action!",
    },
    "applications_title": "MYP Community Project Process Journals, Social Enterprise Micro-Budgets, Universal Ramp Design & Eco-Audits",
    "idu": ("Service as Action & Individuals and Societies", "Integrating mathematical needs-assessment, budgeting, and impact verification across all MYP subject groups."),
    "service": "Direct Year 3 Community Project Blueprint: ready-to-adapt templates for Investigating, Planning, Taking Action, and Reflecting.",
    "rubrics": default_rubrics(15, "Community Project Needs Audit, Break-Even Budget & Impact Report"),
    "summary": [
        "Stratified needs-assessment quota: `n_i = (N_i / N) \u00d7 n` with neutral, non-leading survey wording.",
        "Break-even fundraising: `x_{BE} = \u2308 F / (p - v) \u2309` (`always round UP`); include a `10%` contingency reserve.",
        "Rainwater & soil sizing: `1 m^3 = 1,000 L`, roof `L = Area(m^2) \u00d7 Rain(mm) \u00d7 Runoff`; ramps `tan \u03b8 \u2264 1/12`.",
        "Impact reflection: `% change = ((Post - Pre) / Pre) \u00d7 100%`, paired with spread (`IQR`) and confounder critique.",
    ],
    "glossary": [
        ("Community Project", "Culminating MYP Year 3/4 collaborative service-learning inquiry addressing a real community need."),
        ("Contribution margin", "Unit selling price minus unit variable cost `p - v` available to cover fixed costs."),
        ("Contingency buffer", "Planned `10%\u201315%` budget reserve protecting against unforeseen cost overruns."),
        ("Runoff coefficient", "Fraction (`0.8\u20130.9` for metal/tile roofs) of rainfall captured into gutters."),
    ],
    "reflections": [
        "Conceptual: Why does pairing a story of one person helped with quantitative pre/post data make a Community Project presentation twice as persuasive?",
        "Debatable: When two community needs compete for one small budget, should teams maximise *number of people reached* or *depth of help for the most vulnerable*?",
        "Look Ahead: Welcome to **MYP Mathematics 4 & 5 (Standard & `[EXTENDED]`)**, where every Year 3 foundation blossoms into full analytical power!",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
