"""MYP Mathematics 4 — Chapter 17 (published as Unit 3, Part B): The Unit Circle, Sine and
Cosine Functions and Periodic Motion.

Authored for the 2027 Edition so that the trigonometry-and-periodic-motion strand of the
MYP 4 overview ("Full Circle: Modelling Shape, Motion and Space") has its own teaching
chapter.  Original content; every exercise is generated and verified.
"""
import math
import diagrams as D
from helpers import q
from chapter_builder import assemble_chapter, build_answers_table

_EXACT = {
    0: ("0", "1", "0"), 30: ("1/2", "\u221a3/2", "1/\u221a3"), 45: ("\u221a2/2", "\u221a2/2", "1"),
    60: ("\u221a3/2", "1/2", "\u221a3"), 90: ("1", "0", "undefined"),
    120: ("\u221a3/2", "-1/2", "-\u221a3"), 135: ("\u221a2/2", "-\u221a2/2", "-1"),
    150: ("1/2", "-\u221a3/2", "-1/\u221a3"), 180: ("0", "-1", "0"),
    210: ("-1/2", "-\u221a3/2", "1/\u221a3"), 225: ("-\u221a2/2", "-\u221a2/2", "1"),
    240: ("-\u221a3/2", "-1/2", "\u221a3"), 270: ("-1", "0", "undefined"),
    300: ("-\u221a3/2", "1/2", "-\u221a3"), 315: ("-\u221a2/2", "\u221a2/2", "-1"),
    330: ("-1/2", "\u221a3/2", "-1/\u221a3"), 360: ("0", "1", "0"),
}
_CONTEXTS = [
    "a ferry crossing the lagoon", "a Ferris wheel on the seafront", "a tide gauge in the harbour",
    "a wind turbine on the ridge", "a satellite dish on a rooftop", "a bicycle wheel in a workshop",
    "a clock tower in the old town", "an irrigation pump on the plain",
    "a radio mast on the headland", "a swing in the school playground",
    "a water wheel at the mill", "a drone circling the stadium", "a lighthouse lamp turning at dusk",
    "a seismograph drum in the laboratory", "a cable car on the mountain line",
    "a carousel at the fair", "a solar tracker on the science block", "a buoy bobbing offshore",
    "a pendulum in the physics lab", "a bus wheel on the coastal road",
    "a revolving door at the library", "a potter's wheel in the craft room",
    "a turbine blade in the power station", "a flag turning in the wind",
    "a rooftop anemometer", "a canal lock gate", "a hot-air balloon drifting",
    "a telescope dome rotating", "a kayak paddle mid-stroke", "a skipping rope in the yard",
    "a crane jib swinging", "a millstone turning", "a dog on a running line",
    "a kite looping overhead", "a spinning top", "a conveyor belt drum",
    "a lighthouse beam sweeping", "a rowing oar", "a ceiling fan",
    "a hammer throw in training", "a roulette wheel", "a well bucket rising",
    "a ship's radar aerial", "a roller coaster loop", "a garden sprinkler",
    "a paint roller", "a bicycle pump handle", "a door on its hinge",
]


def _gen(k, marks=None):
    v = k % 10
    ctx = _CONTEXTS[k % len(_CONTEXTS)]
    kk = (k // 10) * 89 + k * 7 + 3

    if v == 0:  # exact unit-circle values
        ang = [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330][kk % 12]
        s, c_, t = _EXACT[ang]
        qd = q(
            f"At {ctx}, a rotating arm is modelled on the unit circle. Without a calculator, state the "
            f"exact values of `sin {ang}°`, `cos {ang}°` and `tan {ang}°`, and name the quadrant of the "
            f"angle.",
            diag_fn=D.unit_circle, diag_h=150,
            diag_kwargs={"angle": ang, "show_sin": True, "show_cos": True},
            marks=marks,
        )
        quad = (ang - 1) // 90 + 1
        return (qd, f"`sin {ang}° = {s}`, `cos {ang}° = {c_}`, `tan {ang}° = {t}`; Quadrant {quad}",
                f"The angle lies in Quadrant {quad}. Read the coordinates of the point on the unit "
                f"circle: `(cos {ang}°, sin {ang}°) = ({c_}, {s})`, and `tan = sin/cos = {t}`.")

    if v == 1:  # amplitude and period from an equation
        a = (kk % 4) + 2
        b = (kk % 5) + 1
        d = (kk % 6) + 1
        per = 360 / b
        qd = q(
            f"The height above mean water level at {ctx} is modelled by `h(t) = {a} sin({b}t°) + {d}`, "
            f"where `t` is measured in some time unit. State the amplitude, the period and the "
            f"midline, and find the maximum and minimum heights.",
            diag_fn=D.trig_curve, diag_h=150,
            diag_kwargs={"fn": "sin", "amp": a, "period": per, "vshift": d, "xmax": 360,
                         "label": f"h = {a} sin({b}t) + {d}"},
            marks=marks,
        )
        return (qd,
                f"Amplitude `{a}`, period `{per:g}°`, midline `h = {d}`, max `{a + d}`, min `{abs(d - a)}`",
                f"For `a sin(bt) + d`: amplitude `|a| = {a}`, period `360°/b = {per:g}°`, midline "
                f"`h = {d}`. The maximum is `{d} + {a} = {a + d}` and the minimum is `{d} - {a} = "
                f"{d - a}`.")

    if v == 2:  # evaluate a trig function at a quadrant angle
        ang = [150, 210, 240, 300, 330, 120][kk % 6]
        fn = ["sin", "cos"][kk % 2]
        s, c_, t = _EXACT[ang]
        val = s if fn == "sin" else c_
        qd = q(
            f"A sensor on {ctx} reports its position through the unit-circle angle `{ang}°`. Find the "
            f"exact value of `{fn} {ang}°`, state its sign, and explain how the quadrant determines "
            f"that sign using an ASTC (All–Sin–Tan–Cos) diagram.",
            marks=marks,
        )
        return (qd, f"`{fn} {ang}° = {val}`",
                f"`{ang}°` lies in Quadrant {(ang - 1) // 90 + 1}. In that quadrant, "
                f"{'sine' if fn == 'sin' else 'cosine'} has the sign shown by ASTC; the reference angle "
                f"is `{min(ang % 180, 180 - ang % 180)}°`, giving magnitude `{val.lstrip('-')}` with the "
                f"quadrant sign.")

    if v == 3:  # solving a trig equation in a range
        cval = [1, 2, -1, -2][kk % 4]
        a = (kk % 3) + 2
        qd = q(
            f"A wave model for {ctx} is `{a} sin x = {cval}` for `0° <= x <= 360°`. Solve for `x`, "
            f"giving both solutions to 1 decimal place, and explain why a sine equation in a full turn "
            f"usually has two solutions.",
            marks=marks,
        )
        base = math.degrees(math.asin(cval / a))
        s1 = base % 360
        s2 = (180 - base) % 360
        return (qd, f"`x = {s1:.1f}°` and `x = {s2:.1f}°`",
                f"`sin x = {cval}/{a} = {cval / a:.4f}`. The principal value is `{base:.1f}°`; the second "
                f"solution is `180° - {base:.1f}° = {s2:.1f}°`. A horizontal line cuts the sine curve "
                f"twice in one period, so two angles share the same sine.")

    if v == 4:  # radian conversion
        if kk % 2 == 0:
            deg = [30, 45, 60, 90, 120, 135, 150, 180][kk % 8]
            num = deg / 180
            txt = {(1, 6): "\u03c0/6", (1, 4): "\u03c0/4", (1, 3): "\u03c0/3", (1, 2): "\u03c0/2",
                   (2, 3): "2\u03c0/3", (3, 4): "3\u03c0/4", (5, 6): "5\u03c0/6", (1, 1): "\u03c0"}.get(
                (int(round(num * 6)), 6), None)
            from fractions import Fraction
            fr = Fraction(deg, 180)
            lab = (f"{fr.numerator}\u03c0/{fr.denominator}" if fr.denominator != 1 else "\u03c0")
            qd = q(
                f"The arm of {ctx} has swept `{deg}°`. Convert this angle to radians, giving an exact "
                f"multiple of `\u03c0`, and state how many radians make one full turn.",
                marks=marks,
            )
            return (qd, f"`{lab}` rad", f"`{deg}° x \u03c0/180 = {lab}`. A full turn is `360° = 2\u03c0` rad.")
        # radians -> degrees
        from fractions import Fraction
        fr = Fraction([1, 1, 2, 3, 5, 7][kk % 6], [6, 4, 3, 4, 6, 4][kk % 6])
        deg = float(fr) * 180
        lab = f"{fr.numerator}\u03c0/{fr.denominator}"
        qd = q(
            f"A control system for {ctx} stores the angle `{lab}` radians. Convert it to degrees and "
            f"explain why engineers often prefer radians in formulas such as `s = r\u03b8`.",
            marks=marks,
        )
        return (qd, f"`{deg:g}°`",
                f"`{lab} x 180/\u03c0 = {deg:g}°`. In radians, arc length is simply `s = r\u03b8` and "
                f"area is `A = \u00bdr\u00b2\u03b8`, with no conversion factor — which is why radians are "
                f"the natural unit for rate and motion formulas.")

    if v == 5:  # amplitude/period from a graph description
        a = (kk % 5) + 1
        per = [90, 120, 180, 240, 360][kk % 5]
        d = (kk % 4)
        qd = q(
            f"Measurements from {ctx} repeat every `{per}°` with a maximum of `{d + a}` and a minimum of "
            f"`{d - a}`. Write a model of the form `y = a sin(bx) + d`, and explain how the maximum and "
            f"minimum determine both `a` and `d`.",
            diag_fn=D.trig_curve, diag_h=150,
            diag_kwargs={"fn": "sin", "amp": a, "period": per, "vshift": d, "xmax": per * 2,
                         "label": f"y = {a} sin({360 // per}x) + {d}"},
            marks=marks,
        )
        return (qd, f"`y = {a} sin({360 // per}x) + {d}`",
                f"Midline `d = (max + min)/2 = ({(d + a)} + {(d - a)})/2 = {d}`; amplitude "
                f"`a = (max - min)/2 = {a}`; `b = 360/period = {360 // per}`.")

    if v == 6:  # tangent behaviour
        ang = [0, 45, 135, 225, 315][kk % 5]
        s, c_, t = _EXACT[ang]
        qd = q(
            f"A surveyor tracking {ctx} records the angle `{ang}°`. State the exact value of "
            f"`tan {ang}°`, and explain why `tan 90°` is undefined while `sin 90°` and `cos 90°` are "
            f"perfectly well defined.",
            marks=marks,
        )
        return (qd, f"`tan {ang}° = {t}`",
                f"`tan = sin/cos`. At `{ang}°`, `sin = {s}` and `cos = {c_}`, so `tan = {t}`. At `90°`, "
                f"`cos 90° = 0`, and division by zero is undefined, so the tangent has a vertical "
                f"asymptote there.")

    if v == 7:  # periodic model: depth of water
        amp = (kk % 3) + 2
        mean = amp + (kk % 4) + 4
        qd = q(
            f"The depth of water at {ctx} is `d(t) = {mean} + {amp} cos(30t°)` metres, `t` hours after "
            f"midnight. Find the maximum and minimum depth, the period, and the two times in the first "
            f"12 hours when the depth equals the mean.",
            diag_fn=D.periodic_motion, diag_h=150,
            diag_kwargs={"amp": amp, "period": 12, "vshift": mean},
            marks=marks,
        )
        return (qd,
                f"Max `{mean + amp} m`, min `{mean - amp} m`, period `12 h`; mean depth at `t = 3 h` and "
                f"`t = 9 h`",
                f"Cosine oscillates between `-1` and `+1`, so `d` ranges from `{mean - amp}` to "
                f"`{mean + amp}`. The period is `360/30 = 12` hours. The depth equals the mean when "
                f"`cos(30t°) = 0`, i.e. `30t = 90, 270`, giving `t = 3` and `t = 9` hours.")

    if v == 8:  # unit circle coordinates / symmetry
        ang = [30, 45, 60][kk % 3]
        s, c_, t = _EXACT[ang]
        qd = q(
            f"On the unit circle used to model {ctx}, the point at `{ang}°` is `P({c_}, {s})`. Using "
            f"symmetry only, write down the coordinates of the points at `180° - {ang}°` and "
            f"`180° + {ang}°`, and explain the symmetry each one uses.",
            diag_fn=D.unit_circle, diag_h=150,
            diag_kwargs={"angle": ang, "extra_angle": 180 - ang},
            marks=marks,
        )
        s2, c2 = _EXACT[180 - ang][0], _EXACT[180 - ang][1]
        s3, c3 = _EXACT[180 + ang][0], _EXACT[180 + ang][1]
        return (qd,
                f"`({c2}, {s2})` and `({c3}, {s3})`",
                f"`180° - {ang}°` is the reflection in the `y`-axis: `(x, y) -> (-x, y)`, giving "
                f"`({c2}, {s2})`. `180° + {ang}°` is the reflection in the origin: `(x, y) -> (-x, -y)`, "
                f"giving `({c3}, {s3})`.")

    # v == 9 : inverse trig in context
    ratio = [(1, 2), (1, 3), (2, 3), (3, 5), (4, 5)][kk % 5]
    deg = math.degrees(math.asin(ratio[0] / ratio[1]))
    qd = q(
        f"On {ctx}, a support strut makes an angle `\u03b8` with the horizontal and `sin \u03b8 = "
        f"{ratio[0]}/{ratio[1]}`. Find `\u03b8` to 1 decimal place, and explain why the calculator's "
        f"inverse sine gives the acute angle here.",
        marks=marks,
    )
    return (qd, f"`\u03b8 = {deg:.1f}°`",
            f"`\u03b8 = sin\u207b\u00b9({ratio[0]}/{ratio[1]}) = {deg:.1f}°`. A strut angle in a real "
            f"structure is between `0°` and `90°`, and the inverse sine returns exactly that principal "
            f"value.")


def build_chapter_qpack(ch: int, n_wes: int = 6):
    seen, cur = set(), 100

    def take(n, marks=None):
        nonlocal cur
        out = []
        while len(out) < n:
            qd, sa, fs = _gen(cur, marks=marks)
            cur += 1
            if qd["q"] in seen:
                continue
            seen.add(qd["q"])
            out.append((qd, sa, fs))
        return out

    return {
        "warmup": take(5),
        "try_sets": [take(4) for _ in range(n_wes)],
        "core": take(25), "developing": take(20), "challenge": take(15), "mixed": take(20),
        "applications": take(10), "crit_a": take(10), "crit_b": take(5), "crit_c": take(8),
        "crit_d": take(6), "exam": take(10), "unit_test": take(10, marks=2), "spiral": take(10),
    }


SPEC = {
    "num": 17,
    "branch": "Geometry and Trigonometry",
    "unit_title": "The Unit Circle, Trigonometric Functions & Periodic Motion",
    "title": "The Unit Circle, Sine and Cosine Functions and Periodic Motion",
    "kicker": "GEOMETRY  \u00b7  UNIT CIRCLE, RADIANS, WAVES & PERIODIC MODELLING",
    "key_concept": "Relationships",
    "related_concepts": "Space, Models, Movement",
    "global_context": "Scientific and technical innovation",
    "exploration": "systems, models, methods; products, processes and solutions",
    "soi": ("Extending triangle relationships onto the unit circle turns a ratio into a function, and "
            "that function models every repeating motion in the physical world."),
    "factual": ("How are sine, cosine and tangent defined on the unit circle for angles of any size, "
                "and how do amplitude, period and midline describe a wave?"),
    "conceptual": ("Why does the same ratio that measures a right triangle also describe a wheel, a "
                   "tide, a sound wave and an alternating current?"),
    "debatable": ("When a periodic model fits historical data well, should engineers trust it to "
                  "predict decades ahead?"),
    "concept_link": ("The **relationships** between an angle and a position on the unit circle generate "
                     "**models** of periodic **movement** in **space**."),
    "gc_link": ("Through **Scientific and technical innovation** (*models, methods, products and "
                "solutions*), students see how one curve underpins tides, sound, electricity and "
                "structural design."),
    "criteria": "A, B, C, D",
    "atl_focus": "Thinking (linking geometry to functions) & Research (using real periodic data responsibly)",
    "intro": ("In earlier years, `sin`, `cos` and `tan` were ratios inside right-angled triangles, "
              "useful only up to `90°`. In this unit we place the triangle inside a circle of radius "
              "`1` and discover that the same ratios become *functions* defined for every angle — and "
              "that those functions repeat. Repetition is the mathematics of tides, sound, alternating "
              "current, wheels, seasons and heartbeats."),
    "objectives": [
        "Define `sin \u03b8`, `cos \u03b8` and `tan \u03b8` as coordinates and ratios on the unit circle for any angle.",
        "Convert exactly between degrees and radians and use `s = r\u03b8`.",
        "State exact values of the trigonometric functions at the special angles and use ASTC signs.",
        "Sketch `y = a sin(bx) + d` and identify amplitude, period, midline and range.",
        "Solve trigonometric equations of the form `sin x = k` in a given interval.",
        "Model a real periodic phenomenon, interpret the parameters and evaluate the model's limitations.",
    ],
    "prior": "MYP 3 Chapter 11 (Right-triangle trigonometry) and MYP 4 Chapter 11 (Sine and cosine rules, bearings, 3D trigonometry)",
    "warmup_diag": lambda c, x, y, w, h: D.right_triangle_trig(
        c, x, y, w, h, a="3", b="4", hyp="5", angle_lbl="\u03b8", mode="trig"),
    "warmup_diag_h": 110,
    "explore": {
        "title": "Why Does a Wheel Draw a Wave?",
        "intro": ("Tape a marker to the rim of a bicycle wheel, hold the bike steady and film the "
                  "marker from the side while a friend turns the wheel at a steady rate."),
        "steps": [
            "Mark the height of the spot against a ruler taped behind the wheel, once for every "
            "`15°` of turn, and tabulate angle against height.",
            "Plot height against angle on squared paper. What shape appears?",
            "Now plot height against *time* while the wheel turns at constant speed. How is this graph "
            "different from the first?",
            "Change the turning speed. Which feature of the graph changes — the height of the peaks or "
            "the distance between them?",
        ],
        "conjecture": ("Height against angle gives a sine curve: `h = r sin \u03b8` measures the vertical "
                       "component of a rotating radius. Height against time is the same shape, stretched "
                       "along the time axis by the speed of turning — which is exactly why the *period* "
                       "`360°/b` appears in `y = a sin(bx) + d`."),
    },
    "sections": [
        {
            "num": "17.1",
            "title": "From Triangle Ratios to the Unit Circle",
            "crit": "A, C",
            "rel": ["Space", "Representation"],
            "paragraphs": [
                "Take a circle of radius `1` centred at the origin. A radius drawn at angle `\u03b8` "
                "(measured anticlockwise from the positive `x`-axis) meets the circle at a point "
                "`P(x, y)`. Then, **by definition**:\n"
                "`cos \u03b8 = x`     `sin \u03b8 = y`     `tan \u03b8 = y / x`\n"
                "For acute angles this agrees exactly with SOH-CAH-TOA, because the right triangle has "
                "hypotenuse `1`. The great advantage is that the definition still works when the angle "
                "passes `90°`, goes beyond `180°`, or even turns negative.",
                "The signs of `sin`, `cos` and `tan` follow the quadrant. A useful memory aid is "
                "**ASTC** — *All, Sin, Tan, Cos* — naming which functions are positive as you move "
                "anticlockwise from Quadrant I. Equivalently, read the signs straight from the "
                "coordinates: `x` is negative on the left, `y` is negative below the axis.",
                "`tan \u03b8` is undefined where `cos \u03b8 = 0`, that is at `90°`, `270°`, ... — the "
                "radius is vertical there, and a vertical line has no finite gradient.",
            ],
            "key_idea": ("Unit-circle definitions", [
                "`cos \u03b8` is the `x`-coordinate, `sin \u03b8` the `y`-coordinate of a point on the unit circle.",
                "The definitions hold for every angle, not only acute ones.",
                "`tan \u03b8 = sin \u03b8 / cos \u03b8` is undefined when `cos \u03b8 = 0`."]),
            "definition": ("Unit circle",
                           "The circle of radius `1` centred at the origin, on which an angle `\u03b8` "
                           "marks the point `(cos \u03b8, sin \u03b8)`."),
            "diagram": {"fn": D.unit_circle, "h": 165,
                        "caption": "On the unit circle, cos θ is the horizontal leg and sin θ the vertical leg of the radius.",
                        "kwargs": {"angle": 52, "show_sin": True, "show_cos": True}},
            "why_it_works": ("Why the circle and the triangle agree",
                             "Drop a perpendicular from `P(cos \u03b8, sin \u03b8)` to the `x`-axis. The "
                             "right triangle has adjacent side `cos \u03b8`, opposite side `sin \u03b8` "
                             "and hypotenuse `1`. SOH-CAH-TOA then gives `sin = opp/hyp = sin \u03b8/1` "
                             "and `cos = adj/hyp = cos \u03b8/1` — identical values, because the "
                             "hypotenuse is exactly `1`. The circle definition is the triangle "
                             "definition plus a rule for what happens when the triangle is no longer "
                             "inside the first quadrant."),
            "did_you_know": ("One curve, four industries",
                             "The `sin` key on a calculator is the same function that predicts tides, "
                             "compresses audio, models alternating current and describes the swing of a "
                             "pendulum. Engineers call it a *sinusoid*."),
            "worked_examples": [
                {"title": "Reading exact values from the circle",
                 "problem": "State the exact values of `sin 150°` and `cos 150°`.",
                 "steps": ["`150°` is in Quadrant II, where `sin` is positive and `cos` is negative.",
                           "The reference angle is `180° - 150° = 30°`.",
                           "So `sin 150° = sin 30° = 1/2` and `cos 150° = -cos 30° = -\u221a3/2`."],
                 "answer": "`sin 150° = 1/2`, `cos 150° = -\u221a3/2`",
                 "check": "The point is up and to the left of the origin, so `y > 0` and `x < 0` ✓"},
                {"title": "An angle beyond 180°",
                 "problem": "Find `sin 240°`, `cos 240°` and `tan 240°`.",
                 "steps": ["`240°` is in Quadrant III, where `sin` and `cos` are both negative and "
                           "`tan` is positive.",
                           "Reference angle `= 240° - 180° = 60°`.",
                           "`sin 240° = -\u221a3/2`, `cos 240° = -1/2`, `tan 240° = \u221a3`."],
                 "answer": "`-\u221a3/2`, `-1/2`, `\u221a3`",
                 "check": "`tan = sin/cos = (-\u221a3/2)/(-1/2) = \u221a3` ✓"},
                {"title": "Where tangent is undefined",
                 "problem": "Explain why `tan 270°` does not exist, using the unit circle.",
                 "steps": ["At `270°` the point on the circle is `(0, -1)`, so `cos 270° = 0`.",
                           "`tan 270° = sin 270°/cos 270° = -1/0`, which is undefined.",
                           "Geometrically the radius is vertical, and a vertical line has no finite "
                           "gradient."],
                 "answer": "Undefined, because `cos 270° = 0`",
                 "check": "The graph of `tan` has a vertical asymptote at `270°` ✓"},
            ],
        },
        {
            "num": "17.2",
            "title": "Radians: The Natural Unit of Angle",
            "crit": "A, C",
            "rel": ["Quantity", "Space"],
            "paragraphs": [
                "A **radian** is the angle subtended at the centre of a circle by an arc equal in length "
                "to the radius. Because the whole circumference is `2\u03c0r`, a full turn is "
                "`2\u03c0` radians.\n"
                "`\u03c0` rad `= 180°`      so      `1° = \u03c0/180` rad      and      `1` rad `= 180/\u03c0 \u2248 57.3°`.\n"
                "Common exact values: `30° = \u03c0/6`, `45° = \u03c0/4`, `60° = \u03c0/3`, "
                "`90° = \u03c0/2`, `180° = \u03c0`, `360° = 2\u03c0`.",
                "Radians are not a whim. With `\u03b8` in radians, arc length is `s = r\u03b8` and sector "
                "area is `A = \u00bdr\u00b2\u03b8`, with no stray `\u03c0/180` in the formula. Every "
                "formula in physics and calculus that involves angles — angular velocity, simple "
                "harmonic motion, the derivative of `sin` — assumes radians for exactly this reason.",
            ],
            "key_idea": ("Radians", ["A full turn is `2\u03c0` radians.",
                                     "`s = r\u03b8` and `A = \u00bdr\u00b2\u03b8` hold only in radians.",
                                     "Degrees are a convention; radians are geometry."]),
            "definition": ("Radian",
                           "The angle subtended at the centre of a circle by an arc whose length equals "
                           "the radius."),
            "table": {"head": ["Degrees", "Radians (exact)", "Radians (3 s.f.)", "Sine"],
                      "rows": [["`0°`", "`0`", "`0`", "`0`"],
                               ["`30°`", "`\u03c0/6`", "`0.524`", "`0.5`"],
                               ["`45°`", "`\u03c0/4`", "`0.785`", "`0.707`"],
                               ["`60°`", "`\u03c0/3`", "`1.05`", "`0.866`"],
                               ["`90°`", "`\u03c0/2`", "`1.57`", "`1`"],
                               ["`180°`", "`\u03c0`", "`3.14`", "`0`"],
                               ["`360°`", "`2\u03c0`", "`6.28`", "`0`"]],
                      "caption": "Exact and decimal radian values for the special angles."},
            "why_it_works": ("Why the arc-length formula has no conversion factor",
                             "By definition, one radian corresponds to an arc of length `r`. So an angle "
                             "of `\u03b8` radians corresponds to an arc of length `\u03b8 x r` — the "
                             "formula is a restatement of the definition. In degrees the same reasoning "
                             "gives `s = (2\u03c0r) x (\u03b8/360)`, which carries the conversion factor "
                             "`2\u03c0/360` explicitly. Radians hide the factor inside the unit itself."),
            "did_you_know": ("Why your calculator has a MODE button",
                             "`sin(30)` in degree mode is `0.5`; in radian mode it is "
                             "`-0.988...`. Aircraft navigation software and spreadsheet trigonometry "
                             "both depend on knowing which mode is active."),
            "worked_examples": [
                {"title": "Converting exactly",
                 "problem": "Convert `135°` to radians in exact form.",
                 "steps": ["Multiply by `\u03c0/180`.",
                           "`135 x \u03c0 / 180 = (135/45)\u03c0/(180/45) = 3\u03c0/4`."],
                 "answer": "`3\u03c0/4` rad",
                 "check": "`3\u03c0/4 = 0.75\u03c0` and `135/180 = 0.75` ✓"},
                {"title": "Arc length in radians",
                 "problem": "A sector has radius `12 cm` and angle `\u03c0/3` rad. Find its arc length.",
                 "steps": ["`s = r\u03b8` requires `\u03b8` in radians.",
                           "`s = 12 x \u03c0/3 = 4\u03c0 cm`."],
                 "answer": "`4\u03c0 cm \u2248 12.6 cm`",
                 "check": "The angle is `60°`, one sixth of a turn, so the arc is `1/6` of "
                          "`2\u03c0 x 12 = 24\u03c0`; `24\u03c0/6 = 4\u03c0` ✓"},
                {"title": "Converting back to degrees",
                 "problem": "Express `5\u03c0/6` radians in degrees.",
                 "steps": ["Multiply by `180/\u03c0`.",
                           "`5\u03c0/6 x 180/\u03c0 = 5 x 30 = 150°`."],
                 "answer": "`150°`",
                 "check": "`5\u03c0/6` is five sixths of `\u03c0 = 180°` ✓"},
            ],
        },
        {
            "num": "17.3",
            "title": "Graphs of Sine, Cosine and Tangent",
            "crit": "A, B",
            "rel": ["Patterns", "Representation"],
            "paragraphs": [
                "Plot `sin \u03b8` for `\u03b8` from `0°` to `360°` and a **sine curve** appears, starting "
                "at `0`, peaking at `1` at `90°`, returning through `0` at `180°`, reaching `-1` at "
                "`270°` and returning to `0` at `360°`. From `360°` onwards the shape repeats exactly — "
                "the function is **periodic** with period `360°` (or `2\u03c0` radians).\n"
                "The **cosine curve** is the same wave, shifted left by `90°`: `cos \u03b8 = sin(\u03b8 + 90°)`.\n"
                "The **tangent curve** is quite different: it repeats every `180°` and has vertical "
                "asymptotes where `cos \u03b8 = 0`.",
                "In the general form\n"
                "`y = a sin(bx) + d`\n"
                "the number `|a|` is the **amplitude** (half the height of the wave), `360°/|b|` is the "
                "**period**, `d` is the **midline**, and the range is from `d - |a|` to `d + |a|`.",
            ],
            "key_idea": ("Wave parameters", ["Amplitude `|a|` = half the peak-to-trough height.",
                                             "Period `= 360°/|b|` in degrees, `2\u03c0/|b|` in radians.",
                                             "Midline `y = d`; the range is `d \u00b1 |a|`."]),
            "definition": ("Periodic function",
                           "A function whose values repeat at regular intervals; the smallest such "
                           "interval is its period."),
            "diagram": {"fn": D.trig_curve, "h": 160,
                        "caption": "The sine curve: one full period is 360°, amplitude 1, midline y = 0.",
                        "kwargs": {"fn": "sin", "amp": 1, "period": 360, "vshift": 0, "xmax": 360,
                                   "label": "y = sin x"}},
            "why_it_works": ("Why b changes the period",
                             "As `x` runs from `0°` to `360°`, the expression `bx` runs from `0°` to "
                             "`360°b`. The wave completes one cycle when `bx` has swept a full `360°`, "
                             "that is when `x = 360°/b`. So increasing `b` *compresses* the wave "
                             "horizontally: `b = 2` halves the period to `180°`, and `b = \u00bd` "
                             "doubles it to `720°`."),
            "did_you_know": ("Sound is a sum of waves",
                             "Any repeating sound can be built by adding sine waves of different "
                             "amplitudes and periods — Fourier's theorem. A tuning app works by "
                             "recovering those amplitudes from a recording."),
            "worked_examples": [
                {"title": "Reading the parameters",
                 "problem": "For `y = 4 cos(2x) - 1`, state the amplitude, period, midline and range.",
                 "steps": ["Amplitude `|a| = |4| = 4`.",
                           "Period `= 360/2 = 180°`.",
                           "Midline `y = -1`.",
                           "Range: `-1 - 4 = -5` to `-1 + 4 = 3`."],
                 "answer": "Amplitude `4`, period `180°`, midline `y = -1`, range `-5 <= y <= 3`",
                 "check": "A graph with these parameters peaks at `3` and bottoms at `-5` ✓"},
                {"title": "Writing a model from data",
                 "problem": "A tide has a maximum depth of `7.2 m` at midnight and a minimum of "
                            "`2.4 m` twelve hours later. Model it with a cosine function of `t` hours.",
                 "steps": ["Midline `d = (7.2 + 2.4)/2 = 4.8`.",
                           "Amplitude `a = (7.2 - 2.4)/2 = 2.4`.",
                           "Period `= 24 h`, so `b = 360/24 = 15`.",
                           "A maximum at `t = 0` means a positive cosine with no phase shift: "
                           "`h = 2.4 cos(15t°) + 4.8`."],
                 "answer": "`h = 2.4 cos(15t°) + 4.8`",
                 "check": "At `t = 0`, `h = 2.4 + 4.8 = 7.2` ✓; at `t = 12`, "
                          "`cos 180° = -1` so `h = 2.4` ✓"},
                {"title": "Sketching one period",
                 "problem": "Describe how to sketch `y = 3 sin(2x)` for `0° <= x <= 180°`.",
                 "steps": ["Period `= 360/2 = 180°`, so one full wave fits the interval.",
                           "Mark the key points `0°, 45°, 90°, 135°, 180°` at heights `0, 3, 0, -3, 0`.",
                           "Join them with a smooth curve and label the amplitude `3` and period "
                           "`180°`."],
                 "answer": "One complete wave, amplitude `3`, period `180°`",
                 "check": "The curve returns to `0` at `90°` and `180°`, as `sin(2x)` requires ✓"},
            ],
        },
        {
            "num": "17.4",
            "title": "Solving Trigonometric Equations",
            "crit": "A, B",
            "rel": ["Patterns", "Equivalence"],
            "paragraphs": [
                "Because a periodic function takes each value more than once, an equation such as "
                "`sin x = 0.5` has **two solutions in each full turn** (and infinitely many if the "
                "domain is unrestricted).\n"
                "The reliable method:\n"
                "1. Find the **principal value** with the inverse function: `x = sin\u207b\u00b9(0.5) "
                "= 30°`.\n"
                "2. Use the **symmetry of the wave** to find the other solution in `0° <= x <= 360°`: "
                "for sine, `x = 180° - 30° = 150°`.\n"
                "3. For cosine, use `x = 360° - \u03b1`; for tangent, add `180°`.\n"
                "4. Check every solution in the original equation and reject any outside the required "
                "interval.",
                "`sin x = k` gives `x = \u03b1` and `x = 180° - \u03b1`; `cos x = k` gives `x = \u03b1` "
                "and `x = 360° - \u03b1`; `tan x = k` gives `x = \u03b1` and `x = \u03b1 + 180°`.",
            ],
            "key_idea": ("Solving trig equations", ["Inverse function first, then symmetry.",
                                                    "Sine: `180° - \u03b1`; cosine: `360° - \u03b1`; tangent: `+180°`.",
                                                    "Always check against the stated interval."]),
            "definition": ("Principal value",
                           "The value returned by the inverse trigonometric function, conventionally in "
                           "`-90°` to `90°` for sine and tangent, and `0°` to `180°` for cosine."),
            "diagram": {"fn": D.trig_curve, "h": 150,
                        "caption": "A horizontal line cuts the sine wave twice per period — the geometric reason a sine equation has two solutions.",
                        "kwargs": {"fn": "sin", "amp": 1, "period": 360, "vshift": 0, "xmax": 360,
                                   "label": "y = sin x"}},
            "why_it_works": ("Why there are exactly two solutions in a turn",
                             "A horizontal line `y = k` with `-1 < k < 1` crosses one arch of the sine "
                             "curve once on the way up and once on the way down. Since one period "
                             "contains exactly one arch above the axis and one trough below, the line "
                             "cuts it exactly twice. At `k = 1` or `k = -1` the two solutions merge into "
                             "one (a tangent touch), and for `|k| > 1` there is no solution at all."),
            "did_you_know": ("Navigation by equation",
                             "Solving `sin \u03b8 = k` is how a flight computer converts a required "
                             "climb rate into a pitch angle, and how a surveyor recovers a bearing from "
                             "measured components."),
            "worked_examples": [
                {"title": "Two solutions in one turn",
                 "problem": "Solve `sin x = 0.6` for `0° <= x <= 360°`, to 1 d.p.",
                 "steps": ["Principal value: `x = sin\u207b\u00b9(0.6) = 36.9°`.",
                           "Second solution: `180° - 36.9° = 143.1°`."],
                 "answer": "`x = 36.9°` or `143.1°`",
                 "check": "`sin 143.1° = sin 36.9° = 0.6` ✓"},
                {"title": "A cosine equation",
                 "problem": "Solve `cos x = -0.4` for `0° <= x <= 360°`, to 1 d.p.",
                 "steps": ["Principal value: `x = cos\u207b\u00b9(-0.4) = 113.6°`.",
                           "Second solution: `360° - 113.6° = 246.4°`."],
                 "answer": "`x = 113.6°` or `246.4°`",
                 "check": "`cos` is negative in Quadrants II and III, matching both answers ✓"},
                {"title": "An equation with a coefficient",
                 "problem": "Solve `2 sin x + 1 = 0` for `0° <= x <= 360°`.",
                 "steps": ["Rearrange: `sin x = -1/2`.",
                           "Principal value `x = -30°`, which is outside the interval; add `360°` to get "
                           "`330°`.",
                           "Second solution: `180° - (-30°) = 210°`."],
                 "answer": "`x = 210°` or `330°`",
                 "check": "`sin 210° = -1/2` and `sin 330° = -1/2` ✓; both are in Quadrants III and IV "
                          "where sine is negative ✓"},
            ],
        },
        {
            "num": "17.5",
            "title": "Modelling Periodic Motion",
            "crit": "B, D",
            "rel": ["Models", "Movement"],
            "paragraphs": [
                "Many real quantities rise and fall in a repeating pattern: tides, temperatures over a "
                "year, daylight hours, the height of a Ferris-wheel seat, the pressure of a sound wave, "
                "the voltage of alternating current. Each can be modelled as\n"
                "`y = a sin(b(t - c)) + d   or   y = a cos(b(t - c)) + d`\n"
                "where\n"
                "* `d` is the **mean level** `= (max + min)/2`;\n"
                "* `a` is the **amplitude** `= (max - min)/2`;\n"
                "* the **period** is the time for one complete cycle, and `b = 360°/period`;\n"
                "* `c` is the **phase shift**, needed when the cycle does not start at the mean or at a "
                "peak.",
                "Choosing between `sin` and `cos` is a matter of convenience, not correctness. Start "
                "with `cos` when the data begins at a maximum, with `sin` when it begins at the mean and "
                "rising, and use a phase shift otherwise.",
                "Every model is a simplification, and Criterion D asks you to say so: a tide model that "
                "ignores the moon's phase will drift, and a temperature model built on one year of data "
                "cannot represent climate change. A model is judged by whether its limitations matter "
                "for the decision being made.",
            ],
            "key_idea": ("Modelling recipe", [
                "`d = (max + min)/2` and `a = (max - min)/2`.",
                "`b = 360°/period`.",
                "Choose `sin` for a start at the mean, `cos` for a start at a peak.",
                "State the limitations of the model explicitly."]),
            "definition": ("Periodic model",
                           "An equation built from sine or cosine that reproduces a repeating pattern "
                           "in measured data."),
            "diagram": {"fn": D.periodic_motion, "h": 160,
                        "caption": "A periodic model with its amplitude and period marked against the midline.",
                        "kwargs": {"amp": 3, "period": 12, "vshift": 6}},
            "worked_examples": [
                {"title": "Ferris wheel height",
                 "problem": "A Ferris wheel of radius `9 m` turns once every `40 s`, and the lowest seat "
                            "is `2 m` above the ground. Model the height of a seat after `t` seconds, "
                            "starting at the lowest point.",
                 "steps": ["Centre height `d = 2 + 9 = 11` and amplitude `a = 9`.",
                           "Period `40 s`, so `b = 360/40 = 9`.",
                           "Starting at the minimum is a negative cosine: `h = -9 cos(9t°) + 11`."],
                 "answer": "`h = 11 - 9 cos(9t°)`",
                 "check": "At `t = 0`, `h = 11 - 9 = 2 m` (lowest) ✓; at `t = 20`, "
                          "`cos 180° = -1` so `h = 20 m` (highest) ✓"},
                {"title": "Interpreting a model",
                 "problem": "For `T = 8 sin(30d°) + 21`, where `T` is the temperature in °C and `d` the "
                            "day number, state the mean, amplitude and period, and find the two days in a "
                            "year when the temperature is `21 °C`.",
                 "steps": ["Mean `21 °C`, amplitude `8 °C`, period `360/30 = 12` (a 12-month cycle).",
                           "`T = 21` when `sin(30d°) = 0`, i.e. `30d = 0` or `180`.",
                           "So `d = 0` or `d = 6` — the two crossings of the mean."],
                 "answer": "Mean `21 °C`, amplitude `8 °C`, period `12`; mean temperature at `d = 0` and "
                           "`d = 6`",
                 "check": "`sin 0 = 0` and `sin 180° = 0` ✓"},
                {"title": "Evaluating a limitation",
                 "problem": "A student models tide height with `h = 1.6 sin(30t°) + 4.2` using one day "
                            "of data. Give two reasons the model may fail next week.",
                 "steps": ["Tides follow a roughly `12.4`-hour cycle, not exactly `12`, so errors "
                           "accumulate.",
                           "Spring and neap tides change the amplitude over a fortnight.",
                           "One day of data cannot reveal either effect."],
                 "answer": "Period drift and changing amplitude; one day of data is too short.",
                 "check": "A model is only valid inside the conditions in which it was fitted."},
            ],
        },
    ],
    "challenge_spotlight": {
        "title": "Designing a Wheel for a Given Ride",
        "problem": ("A designer wants a Ferris wheel whose seats rise from `1.5 m` to `23.5 m` above "
                    "the ground and complete one turn every `36 s`. (a) Write a cosine model for the "
                    "height. (b) Find the height `9` seconds after passing the lowest point. (c) The "
                    "ride must pause for `4` seconds while the seat is above `20 m`. Show whether one "
                    "4-second pause fits inside that window."),
        "hint": ("Amplitude is half the difference of max and min; solve `h(t) = 20` to find the window "
                 "width above 20 m."),
        "solution_outline": ("`d = (23.5 + 1.5)/2 = 12.5`, `a = 11`, `b = 360/36 = 10`, so "
                             "`h = 12.5 - 11 cos(10t°)`. At `t = 9`, `10t = 90°`, giving "
                             "`h = 12.5 - 0 = 12.5 m`. Setting `h = 20` gives `cos(10t°) = -0.6818`, so "
                             "`10t = 133.0°` or `227.0°`, i.e. `t` from `13.3 s` to `22.7 s` — a window "
                             "of `9.4 s`, so a 4-second pause fits with room to spare."),
    },
    "mispractice": [
        {"title": "The Degree/Radian Mix-Up",
         "work": ["Line 1: `sin 30 = 0.5`, so the calculator agrees.",
                  "Line 2: `sin 30 = -0.988` on another calculator, so one of them is broken."],
         "prompt": "What is the difference between the two calculators?",
         "fix": "One is in degree mode and one in radian mode. `sin 30° = 0.5`; `sin(30 rad) = -0.988`."},
        {"title": "Amplitude Confused with Maximum",
         "work": ["Line 1: For `y = 5 sin x + 2`, the amplitude is `7`.",
                  "Line 2: \"Because the highest point is `5 + 2 = 7`.\""],
         "prompt": "What does amplitude measure?",
         "fix": "The amplitude is `5` — half the peak-to-trough height. The maximum value is `7`."},
        {"title": "Period of a Horizontally Compressed Wave",
         "work": ["Line 1: For `y = sin 3x`, the period is `1080°`.",
                  "Line 2: \"Because multiplying by 3 multiplies the period by 3.\""],
         "prompt": "Does a larger `b` stretch or compress the wave?",
         "fix": "`b = 3` compresses the period: `Period = 360/3 = 120°`."},
        {"title": "Missing the Second Solution",
         "work": ["Line 1: Solve `sin x = 0.4` for `0° <= x <= 360°`.",
                  "Line 2: \"`x = 23.6°`, so that is the only answer.\""],
         "prompt": "How many times does a horizontal line cut a sine wave in one turn?",
         "fix": "Twice: `x = 23.6°` and `x = 180° - 23.6° = 156.4°`."},
        {"title": "Negative Sign Lost in the Quadrant",
         "work": ["Line 1: `cos 120°` is in Quadrant II, so `cos 120° = 0.5`.",
                  "Line 2: \"The reference angle gives `1/2`.\""],
         "prompt": "Which sign does cosine take in Quadrant II?",
         "fix": "Cosine is negative in Quadrant II, so `cos 120° = -0.5`."},
        {"title": "Tangent at the Vertical Radius",
         "work": ["Line 1: `tan 90° = 1/0`.",
                  "Line 2: \"So `tan 90° = 0`.\""],
         "prompt": "What does division by zero mean here?",
         "fix": "`tan 90°` is undefined; the tangent graph has a vertical asymptote at `90°`."},
        {"title": "Radians Without Conversion",
         "work": ["Line 1: A sector has `r = 6 cm` and `\u03b8 = 60`.",
                  "Line 2: \"`s = r\u03b8 = 6 x 60 = 360 cm`.\""],
         "prompt": "Which unit must `\u03b8` be in for `s = r\u03b8`?",
         "fix": "Radians: `\u03b8 = \u03c0/3`, so `s = 6 x \u03c0/3 = 2\u03c0 \u2248 6.28 cm`."},
        {"title": "Phase Shift Ignored",
         "work": ["Line 1: A tide peaks at `t = 3 h` rather than `t = 0`.",
                  "Line 2: \"`h = 2 cos(30t°) + 5` still fits because the amplitude is right.\""],
         "prompt": "Which parameter is missing, and what does it shift?",
         "fix": "A phase shift is required: `h = 2 cos(30(t - 3)°) + 5`, so that the peak arrives at "
                "`t = 3`."},
    ],
    "applications": {
        "title": "Wheels, Tides, Sound and Structures",
        "intro": ("Periodic functions are how engineers describe anything that repeats. In this set you "
                  "will build models from real measurements, evaluate them honestly, and use the unit "
                  "circle to reason about rotation."),
        "subject_links": [
            "**Sciences & Physics:** simple harmonic motion, waves, alternating current.",
            "**Design & Engineering:** rotating machinery, wheel design, structures loaded by cyclic "
            "forces.",
            "**Geography:** tides, seasons, daylight hours and climate records.",
        ],
        "diag_fn": D.periodic_motion, "diag_h": 150,
        "diag_caption": "A periodic model with amplitude and period marked — the shape behind tides and wheels.",
        "diag_kwargs": {"amp": 2, "period": 12, "vshift": 5},
    },
    "atl_service": {
        "atl_category": "Thinking",
        "atl_title": "Choosing the Model Before the Formula",
        "atl_text": ("The hardest step in periodic modelling is choosing between `sin` and `cos` and "
                     "deciding whether a phase shift is needed. Thinking critically here means reading "
                     "the data before writing the equation."),
        "service_title": "Measuring a Local Cycle",
        "service_text": ("Record one genuinely periodic quantity in your school or neighbourhood over "
                         "several days — temperature in the courtyard, traffic past the gate, water "
                         "level in a tank, daylight on a notice board. Fit a sine or cosine model, "
                         "present the amplitude and period in plain language, and share the model with "
                         "the group that manages that system so it can be used for planning."),
    },
    "summary": [
        "On the unit circle, `cos \u03b8` is the `x`-coordinate and `sin \u03b8` the `y`-coordinate; this extends the ratios to every angle.",
        "`\u03c0` radians `= 180°`; arc length `s = r\u03b8` and sector area `A = \u00bdr\u00b2\u03b8` require radians.",
        "`y = a sin(bx) + d` has amplitude `|a|`, period `360°/|b|`, midline `y = d` and range `d \u00b1 |a|`.",
        "A trig equation in one full turn usually has two solutions; use the inverse function then the symmetry of the wave.",
        "Periodic models are built from `(max + min)/2` and `(max - min)/2`, with `b = 360°/period`.",
        "Every model has limitations that must be stated when it is used to make a decision.",
    ],
    "glossary": [
        ("Unit circle", "The circle of radius 1 centred at the origin."),
        ("Radian", "The angle subtended by an arc equal in length to the radius."),
        ("Sine", "The `y`-coordinate of a point on the unit circle, or opposite over hypotenuse."),
        ("Cosine", "The `x`-coordinate of a point on the unit circle, or adjacent over hypotenuse."),
        ("Tangent", "The ratio `sin \u03b8 / cos \u03b8`, the gradient of the radius."),
        ("Amplitude", "Half the peak-to-trough height of a wave."),
        ("Period", "The interval over which a periodic function repeats."),
        ("Midline", "The horizontal line halfway between the maximum and minimum values."),
        ("Phase shift", "A horizontal translation of a wave along the `x`-axis."),
        ("Asymptote", "A line that a curve approaches but never reaches."),
        ("Reference angle", "The acute angle between the radius and the `x`-axis, used to evaluate trig values."),
        ("Principal value", "The value returned by an inverse trigonometric function."),
        ("Sinusoid", "Another name for a sine or cosine wave."),
        ("Simple harmonic motion", "Oscillation describable by a sine or cosine function."),
        ("Frequency", "The number of complete cycles per unit time, the reciprocal of the period."),
    ],
    "reflections": [
        "Factual: How do amplitude, period and midline each change the graph of `y = a sin(bx) + d`?",
        "Conceptual: Why does the same function that measures a triangle also model a rotating wheel?",
        "Debatable: When a periodic model fits observed data, how far into the future is it honest to extrapolate?",
        "Look Ahead: Radian measure and trigonometric identities become the working language of calculus in the senior years.",
    ],
    "next_note": "Look Ahead: Radians, inverse trigonometric functions and identities reopen in MYP 5, where trigonometric equations extend to compound angles.",
}

_N_WES = sum(len(s.get("worked_examples", [])) for s in SPEC["sections"])
QP = build_chapter_qpack(SPEC["num"], n_wes=_N_WES)
ANSWERS, GLOSSARY = build_answers_table(SPEC, QP)


def build(bk):
    assemble_chapter(bk, SPEC, QP)
