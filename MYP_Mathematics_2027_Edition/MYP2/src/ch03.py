"""MYP Mathematics 2 — Chapter 03: Rates, Compound Measures and Direct/Inverse Proportion."""
import diagrams as D
from qgen_myp2 import build_chapter_qpack
from chapter_builder import assemble_chapter, build_answers_table, default_rubrics


SPEC = {
    "num": 3,
    "branch": "Number",
    "unit_title": "Motion, Density & Proportional Variation",
    "title": "Rates, Travel Graphs, Currency Exchange and Direct/Inverse Proportion",
    "kicker": "NUMBER  \u00b7  COMPOUND MEASURES, DIRECT (y=kx) & INVERSE (xy=k)",
    "key_concept": "Relationships",
    "related_concepts": "Change, Models, Quantity",
    "global_context": "Globalization and sustainability",
    "exploration": "markets, commodities and commercialization",
    "soi": "Unit rates and variation models express relationships of change between linked quantities across transport networks and global currency markets.",
    "factual": "How are unit prices, speed, density, travel-graph gradients, currency spreads, and direct or inverse variation calculated?",
    "conceptual": "What distinguishes the multiplicative relationship of direct variation (`y = kx`) from inverse variation (`xy = k`) as quantities change?",
    "debatable": "Should foreign-exchange services display a single transparent percentage fee rather than dual buy-sell rate spreads in global markets?",
    "concept_link": "Compound rates and variation **models** quantify **relationships** of **change** between linked physical and financial **quantities**.",
    "gc_link": "Connected to **Globalization and sustainability** (*markets, commodities and commercialization*), unit pricing, freight kinematics, and currency exchange link world trade.",
    "criteria": "A, B, C, D",
    "atl_focus": "Critical-thinking (distinguishing direct vs inverse variation) & Self-management (dimensional analysis)",
    "intro": (
        "Whereas ratios compare quantities of the **same** kind (`cm : cm`), **rates and compound measures** "
        "combine *different* physical dimensions\u2014kilometres per hour (`km/h`), grams per cubic centimetre (`g/cm^3`), "
        "newtons per square metre (`Pa`). This chapter also formalises the algebraic equations and graphs of "
        "**direct proportion** (`y = kx`, line through origin) and **inverse proportion** (`xy = k`, rectangular hyperbola)."
    ),
    "objectives": [
        "Calculate and convert unit rates and compound measures: speed (`v = d/t`), density (`\u03c1 = m/V`), and pressure (`P = F/A`).",
        "Compute multi-stage average speeds using `total distance \u00f7 total time` and convert `km/h \u2194 m/s`.",
        "Formulate and solve algebraic **direct proportion** equations `y = kx` and identify their straight-line graphs through `(0, 0)`.",
        "Formulate and solve **inverse proportion** models `xy = k` (`y = k/x`) and recognise their hyperbolic curves.",
    ],
    "prior": "MYP 2 Chapter 2 (Ratios & proportions) and MYP 1 Chapter 1 (Metric & time conversions)",
    "warmup_diag": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(0, 4), ylim=(0, 200), lines=((50, 0, "d = 50t"),)),
    "warmup_diag_h": 60,
    "explore": {
        "title": "Constant Quotient (`y/x = k`) vs Constant Product (`x \u00b7 y = k`)",
        "intro": "Compare Scenario A (buying `x` solar lanterns at `$15` each, total cost `y`) with Scenario B (`x` workers sharing a `24`-worker-hour painting job, time `y` hours).",
        "steps": [
            "Tabulate `(x, y)` for `x = 1, 2, 3, 4, 6` in both scenarios.",
            "In Scenario A, check `y / x` in every column; in Scenario B, check `x \u00d7 y` in every column.",
            "Plot both sets of points: why does Scenario A form a straight ray through `(0, 0)` while Scenario B curves downward toward both axes without ever touching `(0, 0)`?",
        ],
        "conjecture": "Direct proportion (`y \u221d x`) keeps the **quotient** `y/x = k` invariant (`y = kx`), whereas inverse proportion (`y \u221d 1/x`) keeps the **product** `xy = k` invariant (`y = k/x`).",
    },
    "sections": [
        {
            "num": "3.1",
            "title": "Unit Rates, Speed–Distance–Time & Multi-Stage Average Speed",
            "Badge": "CRITERION A, D  \u2666  CHANGE  \u2666  QUANTITY",
            "paragraphs": [
                "Average speed is defined globally as `v_{avg} = (Total Distance) / (Total Time)`. On a multi-stage journey, **never** average the speeds of individual legs unless those legs lasted for **equal times**!",
                "To convert between `km/h` and `m/s`, use pure unit algebra: `1 km/h = 1,000 m / 3,600 s = (1 / 3.6) m/s`. Thus divide by `3.6` to go `km/h \u2192 m/s`, and multiply by `3.6` to go `m/s \u2192 km/h`.",
            ],
            "why_title": "Why Average Speed on Equal-Distance Legs Is Less Than `(u + v)/2`",
            "why_body": "You spend **more time** travelling on the slower leg than on the faster leg! Hence time-weighting pulls the overall average speed toward the slower speed (`2uv/(u+v)`).",
            "key_terms": [
                ("Unit rate", "Comparison per `1` unit of the second quantity (e.g. `$/kg`, `L/min`)."),
                ("Average speed", "`Total distance \u00f7 Total elapsed time` (including any rest stops!)."),
            ],
        },
        {
            "num": "3.2",
            "title": "Density (`\u03c1 = m/V`), Pressure (`P = F/A`) & Dimensional Units",
            "Badge": "CRITERION A, C  \u2666  QUANTITY  \u2666  EQUIVALENCE",
            "paragraphs": [
                "**Density** measures how tightly mass is packed per unit volume: `\u03c1 = m / V` (`g/cm^3` or `kg/m^3`; note `1 g/cm^3 = 1,000 kg/m^3`, the density of liquid water!). Objects with `\u03c1 < 1.0 g/cm^3` float in freshwater.",
                "**Pressure** measures how concentrated a perpendicular force is over a contact area: `P = F / A` (`N/m^2 = Pascals, Pa`). Wide snowshoes increase `A` to reduce `P` so you don't sink, whereas a sharp needle shrinks `A` to maximise `P`!",
            ],
        },
        {
            "num": "3.3",
            "title": "Direct Proportion (`y \u221d x` \u21d4 `y = kx`)",
            "Badge": "CRITERION A, B  \u2666  MODEL  \u2666  LINEARITY",
            "paragraphs": [
                "Two quantities `x` and `y` are **directly proportional** (`y \u221d x`) if doubling `x` doubles `y` and `y = 0` when `x = 0`. Algebraically, `y = kx` for a non-zero constant of proportionality `k = y/x`.",
                "Watch the trap: `y = 3x + 5` is linear, **not** directly proportional, because its graph misses `(0, 0)` (`y/x` is not constant!).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.linear_graph(c, x, y, w, h, xlim=(0, 5), ylim=(0, 15), lines=((3, 0, "y = 3x (direct)"), (2, 4, "y = 2x + 4 (not direct)")),),
                "h": 66,
                "cap": "Direct proportion requires BOTH linearity AND passing through the origin (0, 0).",
            },
        },
        {
            "num": "3.4",
            "title": "Inverse Proportion (`y \u221d 1/x` \u21d4 `xy = k`)",
            "Badge": "CRITERION A, D  \u2666  MODEL  \u2666  RECIPROCALS",
            "paragraphs": [
                "`y` is **inversely proportional** to `x` (`y \u221d 1/x`) if multiplying `x` by `m` **divides** `y` by `m`, keeping their product constant: `xy = k`, or `y = k / x` (`x > 0`).",
                "Classic real-world examples include travel time at speed `v` over fixed distance `d` (`v \u00b7 t = d`), pump/worker count vs job duration (`n \u00b7 t = k`), and Boyle's gas law (`P \u00b7 V = k`).",
            ],
            "diagram": {
                "fn": lambda c, x, y, w, h: D.curve_graph(c, x, y, w, h, kind="recip", coeffs=(12,), xlim=(0.5, 8), ylim=(0, 16), label="xy = 12"),
                "h": 64,
                "cap": "Hyperbolic graph of inverse proportion y = 12/x approaching both axes asymptotically.",
            },
            "key_terms": [
                ("Direct proportion (`y = kx`)", "Constant ratio `y/x = k`; straight line through `(0, 0)`."),
                ("Inverse proportion (`xy = k`)", "Constant product `xy = k`; hyperbolic curve `y = k/x`."),
            ],
        },
        {
            "num": "3.5",
            "title": "Distance–Time Travel Graphs & Foreign Currency Conversion",
            "Badge": "CRITERION A, D  \u2666  REPRESENTATION  \u2666  TRAVEL & FX",
            "paragraphs": [
                "\u2022 **Distance–Time Travel Graphs:** the **gradient `|\u0394d / \u0394t|` equals speed**! A **horizontal flat segment** (`m = 0`) means the traveller is **stationary (`at rest`)**; a **steeper** slope means higher speed; and a downward return segment heads back toward the starting point.\n"
                "\u2022 **Currency Conversion:** treat exchange rates as unit conversion factors (`1 EUR = 1.08 USD \u21d2 multiply EUR by 1.08 for USD, divide USD by 1.08 for EUR`)!",
            ],
        },
    ],
    "worked_examples": [
        {
            "title": "Two-Stage Journey Average Speed",
            "problem": "A train travels `90 km` at `60 km/h`, stops `15 minutes` at a station, then travels `120 km` at `80 km/h`. Find its overall average speed.",
            "steps": [
                ("Find time for each stage in hours", "`t_1 = 90/60 = 1.5 h`; `t_{stop} = 15/60 = 0.25 h`; `t_2 = 120/80 = 1.5 h`"),
                ("Compute total distance & total time", "`D = 90 + 120 = 210 km`; `T = 1.5 + 0.25 + 1.5 = 3.25 h`"),
                ("Divide `D / T`", "`210 \u00f7 3.25 = 840/13 \u2248 64.6 km/h`"),
            ],
            "answer": "`64.6 km/h` (to `1` d.p.)",
            "check": "Lies sensibly below `(60+80)/2 = 70 km/h` because of the `15`-minute stop \u2713.",
        },
        {
            "title": "Converting `km/h` to `m/s` for Braking Reaction Distance",
            "problem": "A car cruises at `108 km/h`. Convert its speed to `m/s` and find how far it travels during a `0.8 s` driver reaction time.",
            "steps": [
                ("Divide by `3.6`", "`108 \u00f7 3.6 = 30 m/s`"),
                ("Multiply by reaction time", "`d = 30 m/s \u00d7 0.8 s = 24 m`"),
            ],
            "answer": "`30 m/s`; `24 m`",
            "check": "`30 m/s \u00d7 3,600 s = 108,000 m = 108 km` \u2713.",
        },
        {
            "title": "Alloy Density of a Composite Mixture",
            "problem": "`200 cm^3` of copper (`\u03c1 = 8.9 g/cm^3`) is melted with `300 cm^3` of zinc (`\u03c1 = 7.1 g/cm^3`) to make `500 cm^3` of brass. Find the density of the brass.",
            "steps": [
                ("Find mass of each metal (`m = \u03c1V`)", "`m_{Cu} = 8.9 \u00d7 200 = 1,780 g`; `m_{Zn} = 7.1 \u00d7 300 = 2,130 g`"),
                ("Divide total mass by total volume", "`(1,780 + 2,130) / 500 = 3,910 / 500 = 7.82 g/cm^3`"),
            ],
            "answer": "`7.82 g/cm^3`",
            "check": "Weighted toward zinc (`300 > 200`), so slightly below midpoint `8.0` \u2713.",
        },
        {
            "title": "Direct Proportion Equation `y = kx`",
            "problem": "Electrical resistance `R` of a uniform wire is directly proportional to its length `L`. When `L = 12 m`, `R = 4.2 \u03a9`. Find `R` when `L = 30 m`, and `L` when `R = 9.1 \u03a9`.",
            "steps": [
                ("Find proportionality constant `k`", "`k = R / L = 4.2 / 12 = 0.35 \u03a9/m \u21d2 R = 0.35L`"),
                ("Evaluate & solve", "At `L = 30`: `R = 0.35(30) = 10.5 \u03a9`; at `R = 9.1`: `L = 9.1 / 0.35 = 26 m`"),
            ],
            "answer": "`R = 10.5 \u03a9`; `L = 26 m`",
            "check": "`30/12 = 2.5` and `4.2 \u00d7 2.5 = 10.5` \u2713.",
        },
        {
            "title": "Inverse Proportion `xy = k`",
            "problem": "`9` 3D printers fabricate a batch of face-shields in `16 hours`. At the same rate, how many printers are needed to finish in `12 hours`?",
            "steps": [
                ("Compute constant work product `k`", "`k = 9 \u00d7 16 = 144` printer-hours"),
                ("Divide by target time `12 h`", "`n = 144 \u00f7 12 = 12` printers (`3` extra printers)"),
            ],
            "answer": "`12` printers",
            "check": "Shorter time (`12 < 16`) requires **more** printers (`12 > 9`) \u2713.",
        },
        {
            "title": "Pressure Calculation With Area Unit Conversion",
            "problem": "A `600 N` hiker stands on one boot sole of area `250 cm^2`. Calculate the ground pressure in `Pascals` (`N/m^2`).",
            "steps": [
                ("Convert `cm^2` to `m^2` (`\u00f7 10,000`!)", "`250 cm^2 = 250 / 10,000 = 0.025 m^2`"),
                ("Apply `P = F / A`", "`P = 600 / 0.025 = 24,000 Pa` (`24 kPa`)"),
            ],
            "answer": "`24,000 Pa` (`24 kPa`)",
            "check": "`24,000 \u00d7 0.025 = 600 N` \u2713.",
        },
        {
            "title": "Piecewise Distance–Time Travel Graph & Average Speed",
            "problem": "A cyclist rides `18 km` in `45` minutes, rests at a café for `30` minutes, then rides home `18 km` in `45` minutes. Find her outbound speed (`km/h`) and whole-trip average speed (including the rest!).",
            "steps": [
                ("Outbound speed (`45 min = 0.75 h`)", "`18 \u00f7 0.75 = 24 km/h`"),
                ("Total distance (`36 km`) \u00f7 total time (`0.75 + 0.50 + 0.75 = 2.0 h`)", "`36 \u00f7 2.0 = 18 km/h`"),
            ],
            "answer": "Outbound `24 km/h`; whole-trip average `18 km/h`",
            "check": "Rest time adds `0 km` to distance while increasing total elapsed time \u2713!",
        },
    ],
    "mispractices": [
        {"title": "Averaging Two Speeds Directly", "work": "`60 km` out at `30 km/h`, `60 km` back at `60 km/h \u21d2` average `= 45 km/h`.", "prompt": "Compute total time `2 h + 1 h = 3 h`!", "fix": "`v_{avg} = 120 km / 3 h = 40 km/h`."},
        {"title": "Treating `1 hour 45 minutes` as `1.45 hours`", "work": "`70 km/h \u00d7 1.45 h = 101.5 km`.", "prompt": "What fraction of `60` minutes is `45` minutes?", "fix": "`45/60 = 0.75 h \u21d2 70 \u00d7 1.75 = 122.5 km`."},
        {"title": "Using Direct Proportion on an Inverse Worker Problem", "work": "`6` workers take `10` days, so `12` workers take `20` days!", "prompt": "Do twice as many workers take *longer*?", "fix": "Inverse (`w \u00b7 t = 60`): `60 \u00f7 12 = 5` days."},
        {"title": "Multiplying by `3.6` Instead of Dividing (`km/h \u2192 m/s`)", "work": "`72 km/h = 72 \u00d7 3.6 = 259.2 m/s` (almost speed of sound!).", "prompt": "Sanity-check how many metres `72 km` is in `3,600 s`.", "fix": "`72 \u00f7 3.6 = 20 m/s`."},
        {"title": "Converting `cm^2` to `m^2` by Dividing by `100`", "work": "`400 cm^2 = 4 m^2`.", "prompt": "How many `cm^2` fit inside `100 cm \u00d7 100 cm`?", "fix": "`1 m^2 = 10,000 cm^2`, so `400 cm^2 = 0.04 m^2`."},
        {"title": "Calling `y = 2x + 10` Directly Proportional", "work": "`y` goes up steadily with `x`, so `y \u221d x`.", "prompt": "Does doubling `x` from `5` to `10` double `y` (`20` to `30`)?", "fix": "No! Direct proportion requires `c = 0` (`y = kx`)."},
        {"title": "Averaging Densities Without Weighting by Volume", "work": "`100 cm^3` of `\u03c1=2` + `400 cm^3` of `\u03c1=7 \u21d2 \u03c1 = 4.5`.", "prompt": "Find total mass `\u00f7` total volume.", "fix": "`(200 + 2,800) / 500 = 6.0 g/cm^3`."},
        {"title": "Ignoring Stationary Rest Time in Average Speed", "work": "Subtracting a `30`-minute lunch stop before dividing total distance by time.", "prompt": "Distinguish *moving speed* vs *overall journey average speed*.", "fix": "Journey average speed includes all elapsed time between departure and arrival."},
    ],
    "challenge_spotlight": {
        "title": "Catching Up: Relative Speed Puzzle",
        "problem": "Cargo Vessel A leaves port at `08:00` steaming at `18 km/h`. Patrol Boat B leaves the same port along the same route at `10:30` at `33 km/h`. At what clock time and distance from port does B overtake A?",
        "hint": "How much head-start distance has A gained by `10:30`, and at what relative speed (`33 - 18`) does B close that gap?",
        "solution_outline": "In `2.5 h`, A is `18 \u00d7 2.5 = 45 km` ahead. B closes at `33 - 18 = 15 km/h`, taking `45 / 15 = 3 hours` after `10:30` \u2192 **`13:30`** at distance `33 \u00d7 3 = 99 km`!",
    },
    "applications_title": "Transport Engineering, Materials Metallurgy, Hydraulics & Project Staffing",
    "idu": ("Sciences (Physics — Mechanics & Fluids)", "Testing Archimedes water-displacement volumes and densities of mineral specimens and plotting `m` against `V` (`gradient = \u03c1`)."),
    "service": "Auditing school-zone vehicle speeds (`m/s` stopping distances) to campaign for raised pedestrian crossings.",
    "rubrics": default_rubrics(2, "Inverse-Proportion Staffing & Density Quality Audit"),
    "summary": [
        "`v_{avg} = (Total Distance)/(Total Time)`; `1 m/s = 3.6 km/h`; `\u03c1 = m/V`; `P = F/A`.",
        "**Direct proportion** (`y \u221d x`): `y = kx`, constant ratio `y/x = k`, straight line through `(0, 0)`.",
        "**Inverse proportion** (`y \u221d 1/x`): `xy = k` (`y = k/x`), constant product `xy = k`, hyperbola.",
        "Always convert minutes to hours (`\u00f7 60`) and `cm^2 \u2194 m^2` (`10^4`) or `cm^3 \u2194 m^3` (`10^6`) before substituting.",
    ],
    "glossary": [
        ("Compound measure", "Quantity formed by combining two or more base measurements (`km/h`, `g/cm^3`, `N/m^2`)."),
        ("Density (`\u03c1`)", "Mass per unit volume (`\u03c1 = m / V`)."),
        ("Pressure (`P`)", "Perpendicular force per unit area (`P = F / A`, measured in Pascals `Pa`)."),
        ("Direct proportion", "Relationship `y = kx` with constant quotient `y / x = k`."),
        ("Inverse proportion", "Relationship `xy = k` (`y = k/x`) with constant product `xy = k`."),
        ("Constant of proportionality (`k`)", "Invariant multiplier in `y = kx` or invariant product in `xy = k`."),
    ],
    "reflections": [
        "What quick real-sense test immediately tells you whether two variables vary directly or inversely?",
        "Why does unit cancellation (`km/h \u00d7 h = km`) catch formula-inversion mistakes before you even touch a calculator?",
        "Where do hyperbolas (`xy = k`) appear in photography, acoustics, or economics?",
        "How will fractional and negative powers in Chapter 4 connect to `y = kx^{-1}`?",
    ],
}

QP = build_chapter_qpack(SPEC["num"], n_wes=len(SPEC["worked_examples"]))
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
