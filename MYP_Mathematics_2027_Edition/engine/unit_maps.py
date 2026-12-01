"""
unit_maps.py — Curriculum sequencing layer for the MYP Mathematics 1-5 series (2027 Edition).

Each 2027 volume is authored as content chapters in the publisher's spiral order.  This
module re-expresses every volume as the unit sequence supplied in the course overviews
(MYP 2-5) or as the standard IB MYP Year 1 scope (MYP 1), WITHOUT rewriting content:

  * every content chapter is assigned to exactly one unit;
  * a unit may be split into consecutive parts when its topic list spans several chapters;
  * overview units keep their number, order, key concept, related concepts, global context,
    exploration and Statement of Inquiry verbatim;
  * chapters that carry framework content not named in the overview become clearly labelled
    *coherence extension* units placed after the overview units.

Public API
----------
units(level)                  -> list[Unit]
resequence(level, modules)    -> (new_modules, plan)
validate(level, modules)      -> (problems, plan)
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Part:
    modules: List[str]
    title: str
    note: str = ""


@dataclass
class Unit:
    number: int
    title: str
    duration: str
    key_concept: str
    related: List[str]
    global_context: str
    exploration: str
    soi: str
    source: str = ""                 # "overview" | "extension" | "standard"
    provenance: str = ""
    parts: List[Part] = field(default_factory=list)

    @property
    def code(self):
        return f"U{self.number}"

    @property
    def modules(self):
        out = []
        for p in self.parts:
            out.extend(p.modules)
        return out

    @property
    def is_extension(self):
        return self.source == "extension"


# ---------------------------------------------------------------------------
# MYP 1 — standard IB MYP Year 1 scope (no school overview supplied)
# ---------------------------------------------------------------------------
MYP1 = [
    Unit(1, "Number Systems, Place Value, Scales and Time", "5 weeks",
         "Form", ["Quantity", "Representation", "Approximation"],
         "Orientation in space and time",
         "scale, duration, frequency and variability",
         "Positional form and clear representations of quantity allow people to measure scale, duration, and "
         "sensible approximations across everyday life.",
         "overview", "Standard MYP Year 1 number strand.",
         [Part(["ch01"], "Number Systems, Place Value, Scales and Time")]),
    Unit(2, "Directed Numbers and the Four Operations", "5 weeks",
         "Logic", ["Systems", "Quantity", "Change"],
         "Scientific and technical innovation",
         "the natural world and its laws",
         "Logical sign systems extend quantity in opposite directions so that scientists and citizens can track "
         "net change across the natural world.",
         "overview", "Standard MYP Year 1 number strand.",
         [Part(["ch02"], "Directed Numbers and the Four Operations")]),
    Unit(3, "Powers, Roots and Order of Operations", "4 weeks",
         "Form", ["Simplification", "Patterns", "Equivalence"],
         "Scientific and technical innovation",
         "digital life, virtual environments and the information age",
         "Compact exponential forms and shared operational rules capture multiplicative patterns through "
         "simplification while preserving exact equivalence in digital computing.",
         "overview", "Standard MYP Year 1 number strand.",
         [Part(["ch03"], "Powers, Roots and Order of Operations")]),
    Unit(4, "Factors, Multiples and Prime Factorisation", "4 weeks",
         "Logic", ["Patterns", "Equivalence", "Validity"],
         "Fairness and development",
         "authority, security and freedom",
         "Through deductive logic, prime patterns establish unique multiplicative equivalence and guarantee the "
         "validity of digital security.",
         "overview", "Standard MYP Year 1 number strand.",
         [Part(["ch04"], "Factors, Multiples and Prime Factorisation")]),
    Unit(5, "Fractions, Decimals, Percentages and Ratio", "7 weeks",
         "Relationships", ["Equivalence", "Representation", "Quantity"],
         "Personal and cultural expression",
         "artistry, craft, creation, beauty",
         "Equivalent representations of fractional, decimal and percentage quantity reveal the part-to-whole "
         "relationships that shape craft, rhythm and fair comparison.",
         "overview", "Standard MYP Year 1 number strand.",
         [Part(["ch05"], "Fractions, Decimals and Rational Operations",
               "Equivalent fractions and decimals · all four operations with fractions · mixed numbers · "
               "ordering rational numbers on the number line"),
          Part(["ch06"], "Percentages and Introductory Ratios",
               "Percentages as part of 100 · percentage of a quantity · percentage change · two- and three-part "
               "ratio · sharing in a ratio")]),
    Unit(6, "Patterns, Sequences, Expressions and Equations", "7 weeks",
         "Relationships", ["Patterns", "Generalisation", "Equivalence"],
         "Scientific and technical innovation",
         "systems, models and methods that describe change",
         "Generalising a pattern into symbols turns a single observation into a relationship that predicts every "
         "later case.",
         "standard", "Standard MYP Year 1 algebra strand.",
         [Part(["ch07"], "Patterns, Flowcharts, Sequences and Generalisation",
               "Visual and numerical patterns · function machines and flowcharts · term-to-term rules · the nth "
               "term of a linear sequence · generalising in words and symbols"),
          Part(["ch08"], "Algebraic Expressions, Equations and Formulae",
               "Using letters for unknowns · collecting like terms · expanding a single bracket · one- and "
               "two-step equations · substituting into formulae")]),
    Unit(7, "Angles, Polygons and Geometric Constructions", "6 weeks",
         "Form", ["Space", "Patterns", "Validity"],
         "Personal and cultural expression",
         "design, architecture and the geometry of the built world",
         "The form of angle relationships governs every polygon, and construction with straight edge and compass "
         "shows why those relationships must hold.",
         "standard", "Standard MYP Year 1 geometry strand.",
         [Part(["ch09"], "Angles, Polygons and Geometric Constructions")]),
    Unit(8, "Perimeter, Area, 3D Solids, Nets and Volume", "6 weeks",
         "Form", ["Measurement", "Space", "Quantity"],
         "Globalization and sustainability",
         "natural resources and the efficient use of material",
         "Measuring perimeter, area and volume lets us quantify how much material a design needs and how much "
         "space it creates.",
         "standard", "Standard MYP Year 1 geometry and measurement strand.",
         [Part(["ch10"], "Perimeter, Area, 3D Solids, Nets, Surface Area and Volume")]),
    Unit(9, "Coordinates, Scale Diagrams and Transformations", "5 weeks",
         "Relationships", ["Space", "Representation", "Movement"],
         "Orientation in space and time",
         "maps, navigation and the language of location",
         "Coordinate relationships and rigid transformations describe position and movement precisely enough to "
         "navigate and to design.",
         "standard", "Standard MYP Year 1 geometry strand.",
         [Part(["ch11"], "Coordinates, Compass Location, Scale Diagrams and Transformations")]),
    Unit(10, "Sets, Data and Probability", "7 weeks",
         "Logic", ["Representation", "Validity", "Patterns"],
         "Identities and relationships",
         "how groups and individuals are described, counted and compared",
         "Logical classification into sets lets us summarise data honestly and reason about chance in a "
         "measurable way.",
         "standard", "Standard MYP Year 1 statistics and probability strand.",
         [Part(["ch12"], "Sets, Logical Classification and Two-Set Venn Diagrams",
               "Sets and notation · universal and empty sets · two-set Venn classification · surveys"),
          Part(["ch13"], "Data Management, Averages, Pictograms and Line Graphs",
               "Collecting and organising data · pictograms, bar and pie charts · dot plots and line graphs · "
               "mean, median, mode and range · misleading graphs"),
          Part(["ch14"], "Chance, Sample Spaces and Introductory Probability",
               "The probability scale · sample spaces · single events · complements · relative frequency")]),
]


# ---------------------------------------------------------------------------
# MYP 2 — "MYP2 Course Overview v2" (6 overview units + 1 extension)
# ---------------------------------------------------------------------------
MYP2 = [
    Unit(1, "Ratios, Rates and Proportions: Sharing Our World Fairly", "6 weeks",
         "Relationships", ["Simplification", "Quantity"],
         "Globalization and sustainability",
         "financial, economic and environmental well-being; consumption and sustainable use of resources",
         "Simplifying the relationships between quantities allows us to make fair, sustainable decisions about "
         "how we use and share the world's resources.",
         "overview", "Overview Unit 1 — ratios as fractions, equivalent ratios, simplifying, dividing in a ratio, "
         "rates and unit rates, proportions, percentages and proportional reasoning.",
         [Part(["ch02"], "Ratios, Proportions and Scale Drawings",
               "Ratios as fractions · equivalent and simplified ratios · dividing a quantity in a ratio · "
               "proportion equations · scale drawings"),
          Part(["ch03"], "Rates, Unit Rates and Direct Proportion",
               "Rates and unit rates · best-buy comparisons · travel and conversion graphs · direct and inverse "
               "proportion"),
          Part(["ch04"], "Percentages, Significant Figures and Index Notation",
               "Percentage change and reverse percentages · significant figures · integer indices · applying "
               "proportional reasoning to fair-share decisions")]),
    Unit(2, "Sets, Venn Diagrams and Probability", "6 weeks",
         "Logic", ["Representation", "Justification"],
         "Fairness and development",
         "equal access, distribution of opportunity and democratic decision-making",
         "Logically classifying outcomes into sets lets us quantify uncertainty and justify fair decisions.",
         "overview", "Overview Unit 2 — sets and notation, types of sets, two-set and three-set Venn diagrams, "
         "sample space and single events, combined probability with Venn and tree diagrams.",
         [Part(["ch13"], "Sets, Venn Diagrams and Probability",
               "Set notation and types of sets · two-set and three-set Venn diagrams · sample space and single "
               "events · combined probability · two-way tables · tree diagrams and relative frequency")]),
    Unit(3, "Integers: Charting Human Exploration", "5 weeks",
         "Relationships", ["Quantity", "Change"],
         "Orientation in space and time",
         "discovery, exploration and the human urge to chart the unknown",
         "Charting quantity in two directions lets us record exploration, change and the passage of time.",
         "overview", "Overview Unit 3 — integers and the number line, adding and subtracting integers, sign rules, "
         "absolute value and reference points, human exploration case studies.",
         [Part(["ch01"], "Integers, Number Lines and Absolute Value",
               "Integers and the number line · adding and subtracting integers · sign rules for multiplication "
               "and division · absolute value and reference points · temperature, altitude and timeline studies")]),
    Unit(4, "Speaking in Symbols: Algebraic Expressions and Equations", "6 weeks",
         "Relationships", ["Simplification", "Equivalence"],
         "Personal and cultural expression",
         "the language of mathematics as a form of expression and communication",
         "Symbolic relationships express general truths that words alone cannot capture with the same precision.",
         "overview", "Overview Unit 4 — variables and forming expressions, simplifying like terms, expanding a "
         "single bracket, solving one- and two-step equations, forming and solving equations from word problems.",
         [Part(["ch05"], "Symbols, Expressions and the Index Laws",
               "Variables and forming expressions · collecting like terms · expanding a single bracket · "
               "factorising linear expressions · index laws for multiplication and division"),
          Part(["ch06"], "Equations, Formulae and Inequalities",
               "One- and two-step equations · multi-step equations with brackets · formulae and substitution · "
               "forming equations from word problems · inequalities on the number line")]),
    Unit(5, "Shaping Fair Spaces: 2D and 3D Geometry in Community Design", "6 weeks",
         "Form", ["Space", "Quantity"],
         "Fairness and development",
         "designing shared public space so that it is safe, functional and open to all",
         "Understanding the form of two- and three-dimensional shapes lets us design spaces that are fair, "
         "functional and sustainable.",
         "overview", "Overview Unit 5 — 2D shape properties and angle sums, perimeter and area of polygons, "
         "circumference and area of circles, 3D properties and nets, surface area and volume of prisms.",
         [Part(["ch08"], "Angles, Polygons and Geometric Reasoning",
               "2D shape properties · angle sums for triangles and polygons · parallel lines and transversals · "
               "triangle and quadrilateral reasoning · constructions and bearings"),
          Part(["ch09"], "Perimeter, Area and Circles",
               "Perimeter and area of polygons · trapezia and kites · composite 2D shapes · circumference and "
               "area of circles"),
          Part(["ch10"], "3D Shapes, Nets, Surface Area and Volume",
               "3D shape properties and nets · plans and elevations · surface area and volume of prisms · "
               "cylinders · volume–capacity–mass links")]),
    Unit(6, "The Average Story: Summarizing Data for a Sustainable School", "5 weeks",
         "Form", ["Quantity", "Representation"],
         "Globalization and sustainability",
         "human impact on the environment; using evidence to track and reduce it",
         "Summarising the form of a data set lets us tell an honest story about our impact and act on it.",
         "overview", "Overview Unit 6 — collecting and organising data, frequency tables, mean, median and mode, "
         "range and choosing the best average, bar, pie and dot plots.",
         [Part(["ch12"], "Collecting Data and Telling Its Story",
               "Census versus sample · frequency tables · bar, pie and dot plots · stem-and-leaf · mean, median, "
               "mode and range · choosing the best average · spotting misleading graphs")]),
    Unit(7, "Patterns and Position: Transformations, Sequences and Graphs", "5 weeks",
         "Relationships", ["Patterns", "Space", "Models"],
         "Scientific and technical innovation",
         "systems, models and methods that describe how quantities change together",
         "A pattern that survives transformation, and a relationship that changes at a constant rate, can both "
         "be modelled, predicted and generalised.",
         "extension", "Coherence extension: the official MYP Year 2 geometry (transformations) and algebra "
         "(sequences, mappings, y = mx + c) strands, which the overview does not name explicitly.",
         [Part(["ch11"], "Transformations: Translations, Reflections, Rotations and Enlargements",
               "Translations and vectors of movement · reflections · rotations · enlargements and scale factors · "
               "combining transformations · symmetry in design"),
          Part(["ch07"], "Linear Sequences, Mappings and Straight-Line Graphs",
               "Linear sequences and the nth term · function mappings · coordinates and gradients · y = mx + c · "
               "modelling with straight lines")]),
]


# ---------------------------------------------------------------------------
# MYP 3 — "MYP3 Course Overview v2" (7 overview units + 2 extensions)
# ---------------------------------------------------------------------------
MYP3 = [
    Unit(1, "Real Numbers and Their Utility in Life", "6 weeks",
         "Logic", ["Justification", "Generalization"],
         "Scientific and technical innovation",
         "adaptation, ingenuity and progress; the impact of discovery and invention",
         "Logically justifying and generalising patterns within number systems can drive scientific discovery "
         "and technical innovation.",
         "overview", "Overview Unit 1 — rational and irrational numbers, square and cube roots, simplifying "
         "radicals, index laws, scientific notation, applications in finance and rates.",
         [Part(["ch04"], "Algebraic Fractions and Rearranging Formulae",
               "Simplifying, multiplying, dividing, adding and subtracting algebraic fractions · rearranging "
               "complex formulae · multi-step linear equations"),
          Part(["ch01"], "Sets, Real Numbers and Venn Diagrams",
               "Number sets and set notation · Venn diagrams and classification · rational and irrational numbers"),
          Part(["ch02"], "Index Laws and Scientific Notation",
               "Integer and fractional indices · index laws · standard form A × 10ⁿ · scientific measurement"),
          Part(["ch03"], "Surds, Roots and Measurement Bounds",
               "Square and cube roots · simplifying radicals · rationalising · rounding and measurement bounds")]),
    Unit(2, "Triangles: Classification, Congruence and Similarity", "6 weeks",
         "Form", ["Space", "Equivalence"],
         "Orientation in space and time",
         "turning points in spatial understanding; how measurement of the physical world evolved",
         "Justifying the equivalence of shapes through congruence and similarity reveals the deep structure of "
         "space.",
         "overview", "Overview Unit 2 — classifying triangles and angle properties, congruent triangles (SSS, "
         "SAS, ASA, RHS), similar triangles and scale, Pythagoras' theorem, right-triangle trigonometry, "
         "triangulation and applications.",
         [Part(["ch09"], "Congruence, Similarity and Deductive Proof",
               "Triangle classification and angle properties · congruent triangles (SSS, SAS, ASA, RHS) · "
               "similar triangles and scale factors · deductive proof · tessellations"),
          Part(["ch10"], "Pythagoras' Theorem in 2D and 3D",
               "Squares and roots · Pythagoras in 2D · the converse · 3D applications and distance"),
          Part(["ch05"], "Expanding, Factorising and Rearranging",
               "Expanding two binomials and the special identities · factorising monic and non-monic "
               "quadratics · fractional linear equations · changing the subject of a formula"),
          Part(["ch08"], "Quadratic Functions, Sequences and Parabolas",
               "Quadratic equations · non-linear sequences · the parabola and its key features"),
          Part(["ch11"], "Right-Triangle Trigonometry and Triangulation",
               "Sine, cosine and tangent ratios · finding sides and angles · angles of elevation and depression · "
               "triangulation and real-world measurement")]),
    Unit(3, "Lines of Consequence: Linear Relationships and Human Decision-Making", "5 weeks",
         "Relationships", ["Patterns", "Models"],
         "Personal and cultural expression",
         "how we model choices and consequences in everyday and community life",
         "Linear relationships let us predict consequences, compare options and make reasoned decisions.",
         "overview", "Overview Unit 3 — rate of change (slope), slope-intercept form and writing equations, "
         "graphing and interpreting linear models, comparing linear models to make decisions.",
         [Part(["ch06"], "Coordinate Geometry and Linear Functions",
               "Coordinates, distance and midpoint · gradient as rate of change · y = mx + c · parallel and "
               "perpendicular lines · graphing and interpreting linear models")]),
    Unit(4, "Where Lines Meet: Linear Systems for Social Entrepreneurs", "6 weeks",
         "Logic", ["Equivalence", "Systems"],
         "Fairness and development",
         "entrepreneurship, budgeting and financial decision-making that serves a community",
         "Logically comparing equivalent expressions lets us find the point where competing plans balance.",
         "overview", "Overview Unit 4 — introduction to systems of linear equations, solving by substitution, "
         "solving by elimination, break-even analysis, special cases (no or infinite solutions).",
         [Part(["ch07"], "Simultaneous Linear Equations and Linear Regions",
               "Systems of linear equations · substitution · elimination · break-even analysis · no solution and "
               "infinitely many solutions · graphing linear regions")]),
    Unit(5, "Minimal Waste, Maximum Space: 3D Shapes and Sustainable Design", "6 weeks",
         "Relationships", ["Space", "Measurement"],
         "Globalization and sustainability",
         "minimising waste and using material and space efficiently",
         "Understanding the relationships between surface area and volume lets us minimise waste and maximise "
         "usable space.",
         "overview", "Overview Unit 5 — properties of 3D shapes, nets and surface area of prisms, surface area of "
         "cylinders, cones and pyramids, volume of prisms and cylinders, comparing shapes for efficiency.",
         [Part(["ch12"], "Circles, Sectors and 3D Mensuration",
               "Circumference and area of circles · arcs and sectors · nets and surface area of prisms, "
               "cylinders, cones and pyramids · volume of prisms, cylinders, cones and spheres · comparing "
               "shapes for material efficiency")]),
    Unit(6, "Paired Up: Investigating Relationships in Data", "5 weeks",
         "Relationships", ["Representation", "Validity"],
         "Identities and relationships",
         "how paired data reveal the relationships that shape well-being and community life",
         "Representing paired data faithfully lets us judge whether an apparent relationship is real and useful.",
         "overview", "Overview Unit 6 — bivariate data and scatter plots, line of best fit, two-way tables and "
         "relative frequency, ethical survey design and data collection.",
         [Part(["ch13"], "Bivariate Data, Scatter Graphs and Ethical Surveys",
               "Bivariate data and scatter plots · line of best fit and cautious interpretation · two-way tables "
               "and relative frequency · ethical survey design · sampling and bias")]),
    Unit(7, "Transformed: The Mathematics of Pattern Across Cultures", "6 weeks",
         "Form", ["Space", "Patterns"],
         "Personal and cultural expression",
         "histories of ideas, fields and disciplines",
         "The form of a pattern survives transformation, and the rule of that survival — held in space "
         "and repeated in patterns — is written into the craft of cultures across the world.",
         "overview", "Overview Unit 7 — translations, reflections, rotations, enlargements (dilations), "
         "combining transformations, cultural pattern research.",
         [Part(["ch16"], "Transformations, Symmetry and Cultural Pattern",
               "Translations · reflections · rotations · enlargements and scale factors · combining "
               "transformations · symmetry groups in ornament · cultural pattern research")]),
    Unit(8, "Chance and Reasoning: Probability", "5 weeks",
         "Logic", ["Systems", "Validity"],
         "Fairness and development",
         "using evidence about chance to reason fairly about risk and opportunity",
         "Probability is the logic of uncertainty: it lets us quantify chance and test whether a claim about "
         "risk is justified.",
         "extension", "Coherence extension: the official MYP Year 3 probability strands (sample-space "
         "reasoning, two-way tables, conditional and tree-diagram probability).",
         [Part(["ch14"], "Sample Spaces, Two-Way Tables, Trees and Conditional Probability",
               "Sample spaces and grids · two-way tables · conditional probability · tree diagrams · Venn "
               "probability · expectation")]),
    Unit(9, "The MYP Community Project: Inquiry, Budgeting and Impact", "6 weeks",
         "Form", ["Models", "Validity"],
         "Globalization and sustainability",
         "data-driven community action",
         "Structuring a Community Project with valid survey design, honest budgeting and measurable impact "
         "turns inquiry into sustainable action.",
         "extension", "MYP 3–4 requirement: the Community Project.",
         [Part(["ch15"], "The MYP Community Project: Needs-Assessment Surveys, Budgeting and Impact Evaluation",
               "Needs analysis · sampling and validity · budgeting · impact evaluation")]),
]


# ---------------------------------------------------------------------------
# MYP 4 — "MYP4 Course Overview v2" (6 overview units + extensions)
# ---------------------------------------------------------------------------
MYP4 = [
    Unit(1, "Representation: Turning Data into Valid Evidence", "4 weeks",
         "Form", ["Simplification", "Validity"],
         "Globalization and sustainability",
         "human impact on the environment; consumption of resources and sustainable use of systems",
         "Simplifying the form of a data set into valid statistical measures reveals patterns of human "
         "environmental impact and supports sustainable decision-making.",
         "overview", "Overview Unit 1 — types of data and representing a data set, central tendency, spread and "
         "standard deviation, interpreting distributions and judging validity, data-driven innovation proposal.",
         [Part(["ch01"], "Number Systems, Sets and Venn Diagrams",
               "Special number sets · set-builder and interval notation · set operations and De Morgan's laws "
               "· 2- and 3-set Venn diagrams · classifying data by set"),
          Part(["ch13"], "Representing Data: Centre, Spread and Validity",
               "Types of data · frequency tables and charts · mean, median and mode from grouped data · quartiles, "
               "interquartile range and box plots · cumulative frequency · standard deviation · judging validity")]),
    Unit(2, "Many Forms, One Quantity", "8 weeks",
         "Form", ["Equivalence", "Quantity"],
         "Globalization and sustainability",
         "representing the same quantity in different forms to compare and conserve resources",
         "Equivalent forms of a quantity let us move between currencies, units and algebraic representations "
         "without losing value.",
         "overview", "Overview Unit 2 — rational and irrational numbers, fractional exponents, absolute value, "
         "direct and indirect proportion, currency and unit conversion, using patterns to work backwards, "
         "quadratic functions and equivalent forms.",
         [Part(["ch02"], "Indices, Standard Form, Surds and Bounds",
               "Fractional and negative indices · standard form · surds · rational and irrational numbers · "
               "absolute value · error intervals and bounds"),
          Part(["ch03"], "Proportion, Conversion and Exponential Growth",
               "Direct and indirect proportion · currency and unit conversion · reverse percentage and working "
               "backwards · simple and compound interest · exponential growth"),
          Part(["ch06"], "Quadratic Equations in Equivalent Forms",
               "Factorising · completing the square · the quadratic formula · discriminant · equivalent forms and "
               "their graphs")]),
    Unit(3, "Full Circle: Modelling Shape, Motion and Space", "8 weeks",
         "Relationships", ["Space", "Models"],
         "Scientific and technical innovation",
         "how models of shape and motion generate products, processes and solutions",
         "The relationships of measurement and space generate models and methods that turn shape and motion into "
         "solutions.",
         "overview", "Overview Unit 3 — right-angled triangles and trigonometric ratios, the unit circle, sine and "
         "cosine functions, modelling periodic motion, circle segments and sectors, volumes of 3D shapes, 3D "
         "orientation, nets and plans.",
         [Part(["ch11"], "Right and Non-Right Triangles, Bearings and 3D Problems",
               "Trigonometric ratios · bearings · sine and cosine rules · 3D trigonometry"),
          Part(["ch17"], "The Unit Circle, Sine and Cosine Functions, Periodic Motion",
               "Angles of any size and the unit circle · radians · sine and cosine graphs · amplitude, period "
               "and midline · solving trigonometric equations · modelling periodic motion"),
          Part(["ch12"], "Arcs, Sectors, Segments and Composite 3D Solids",
               "Arc length and sector area · segments · volumes of cones, spheres and frustums · composite solids "
               "· 3D orientation, nets and plans")]),
    Unit(4, "The Logic of Proof: Circles, Fractions and Rational Functions", "7 weeks",
         "Logic", ["Justification", "Equivalence"],
         "Personal and cultural expression",
         "histories of ideas and the analysis and argument that carry them across cultures",
         "Logical justification in algebraic and geometric systems is a language of analysis and argument that "
         "has carried mathematical ideas across cultures.",
         "overview", "Overview Unit 4 — circle theorems I (angle properties), circle theorems II (intersecting "
         "chords and triangle problems), algebraic fractions (simplify, multiply, divide), algebraic fractions "
         "(add, subtract, equivalent methods), rational functions, historical and cultural connections.",
         [Part(["ch10"], "Deductive Geometry, Similarity and Circle Theorems",
               "Deductive proof · similarity scale factors · circle theorems I and II · alternate segment "
               "theorem · intersecting chords"),
          Part(["ch04"], "Algebraic Fractions and Rational Expressions",
               "Simplifying algebraic fractions · multiplying and dividing · adding and subtracting · equivalent "
               "methods · rational functions and complex formulae")]),
    Unit(5, "Reading Between the Points: Scatter Graphs, Regression and Reasonable Conclusions", "6 weeks",
         "Relationships", ["Validity", "Models"],
         "Globalization and sustainability",
         "using data to distinguish real relationships from coincidence",
         "Modelling bivariate relationships lets us distinguish genuine correlation from coincidence and reach "
         "reasonable, valid conclusions.",
         "overview", "Overview Unit 5 — bivariate data and scatter graphs, line of best fit, linear regression and "
         "correlation coefficient, interpolation versus extrapolation, correlation versus causation.",
         [Part(["ch14"], "Bivariate Data, Regression and Probability Reasoning",
               "Scatter graphs · line of best fit · correlation coefficient and regression · interpolation and "
               "extrapolation · correlation versus causation · sample spaces, Venn and tree probability")]),
    Unit(6, "Living Within the Lines: Equivalence, Inequalities and Real-World Limits", "6 weeks",
         "Logic", ["Equivalence", "Systems"],
         "Fairness and development",
         "mathematical constraints and equitable access to resources",
         "Using logically equivalent transformations of inequalities, we can model the real limits within which "
         "fair decisions must be made.",
         "overview", "Overview Unit 6 — equivalence transformations and linear inequalities, compound inequalities "
         "and interval notation, non-linear (quadratic) inequalities, graphing inequality regions in two "
         "dimensions, real-world constraint modelling.",
         [Part(["ch05"], "Coordinate Geometry, Linear Systems and Inequalities",
               "Linear functions and simultaneous equations · linear inequalities · compound inequalities and "
               "interval notation · graphing linear regions · constraint modelling"),
          Part(["ch07"], "Functions, Domain, Range and Modulus Models",
               "Function notation · domain and range · piecewise and modulus functions · modelling real limits")]),
    Unit(7, "Functions, Sequences and Algorithmic Thinking", "5 weeks",
         "Logic", ["Systems", "Patterns"],
         "Scientific and technical innovation",
         "digital life, virtual environments and the information age",
         "Algorithmic and network logic turns repeated patterns into efficient, verifiable processes.",
         "extension", "Coherence extension: the official MYP Year 4 algebra strands — function families, "
         "sequences, algorithms and networks.",
         [Part(["ch08"], "Quadratic, Cubic, Reciprocal and Exponential Functions",
               "Shape and key features of function families · transformations of graphs · sketch graphs and "
               "modelling"),
          Part(["ch09"], "Arithmetic, Quadratic and Geometric Sequences",
               "Arithmetic sequences and nth term · quadratic sequences · geometric sequences · recurrence and "
               "financial sequences"),
          Part(["ch15"], "Algorithms, Flowcharts, Networks and Graph Theory",
               "Algorithms and flowcharts · networks and graph theory · shortest paths and spanning trees")]),
    Unit(8, "The MYP Community Project: Sampling, Optimization and Sustainable Action", "4 weeks",
         "Form", ["Models", "Validity"],
         "Globalization and sustainability",
         "data-driven decision-making for sustainable community action",
         "Structuring a community project with valid sampling, constrained optimization and honest approximation "
         "grounds sustainable action in evidence.",
         "extension", "MYP 3–4 requirement: the Community Project.",
         [Part(["ch16"], "The MYP Community Project: Sampling, Optimization and Sustainable Action",
               "Needs assessment · sampling and validity · optimization under constraints · impact evaluation")]),
]


# ---------------------------------------------------------------------------
# MYP 5 — "MYP 5 MATHEMATICS OVERVIEW" (7 overview units + extensions)
# ---------------------------------------------------------------------------
MYP5 = [
    Unit(1, "Patterns that Predict: Sequences & Generalisations", "3–4 weeks",
         "Form", ["Patterns", "Generalization"],
         "Scientific and technical innovation",
         "mathematical puzzles, principles and discoveries",
         "The form of patterns, through generalization, reveals mathematical principles and discoveries that "
         "solve puzzles and drive scientific and technical innovation.",
         "overview", "Overview Unit 1 — finding patterns in sequences, making generalisations, arithmetic and "
         "geometric sequences; pre-calculus: comparing arithmetic and geometric change, evaluating and graphing "
         "exponential expressions, polynomial behaviour (degree, end behaviour) as an extension of sequences.",
         [Part(["ch07"], "Sequences and Generalisation",
               "Arithmetic, quadratic and geometric sequences · nth term · generalisation from patterns · "
               "financial recurrences"),
          Part(["ch08"], "Series, Sigma Notation and Annuities",
               "Arithmetic and geometric series · sigma notation · sum to infinity · annuities and future value"),
          Part(["ch05"], "Polynomials and Rational Functions: Degree, Zeros and End Behaviour",
               "Degree, leading coefficient and end behaviour · remainder and factor theorems · zeros, "
               "multiplicity and turning points · asymptotes and rational behaviour")]),
    Unit(2, "Chance & Certainty: Probability Systems", "3 weeks",
         "Logic", ["Systems", "Justification"],
         "Identities and relationships",
         "personal efficacy and agency; attitudes, motivations and independent decisions",
         "Logic applied to probability systems, through justification, develops personal efficacy and agency that "
         "shape attitudes and independent decisions.",
         "overview", "Overview Unit 2 — simple probability, probability systems, conditional probability.",
         [Part(["ch15"], "Probability Systems and Conditional Probability",
               "Sample spaces and grids · Venn and two-way tables · mutual exclusivity and the addition law · "
               "independent and dependent trees · expectation · conditional probability and Bayes · combinatorics")]),
    Unit(3, "Transforming Change: Functions & Exponentials", "3–4 weeks",
         "Form", ["Change", "Models"],
         "Orientation in space and time",
         "scale, duration, frequency and variability across space and time",
         "The form of change, expressed through models, orients our understanding of scale, duration, frequency "
         "and variability across space and time.",
         "overview", "Overview Unit 3 — transforming functions, exponential functions; pre-calculus: exponential "
         "growth and decay, logarithms (definition, properties, solving equations), inverses, data fitting with "
         "exponential and logarithmic models, polynomial and rational function behaviour as linked "
         "transformations.",
         [Part(["ch06"], "Functions, Transformations, Composites and Inverses",
               "Relations and functions · domain and range · graph transformations · composite and inverse "
               "functions · exponential functions and their inverses"),
          Part(["ch03"], "Exponential Growth, Decay and Logarithms",
               "Exponential models k·aˣ + c · growth and decay · logarithm laws · solving exponential equations · "
               "data fitting")]),
    Unit(4, "Measuring the World: Trigonometry & Periodic Functions", "3–4 weeks",
         "Relationships", ["Measurement", "Space"],
         "Scientific and technical innovation",
         "systems, models and methods that produce innovative products, processes and solutions",
         "Relationships of measurement and space generate systems, models and methods that produce innovative "
         "solutions for the physical world.",
         "overview", "Overview Unit 4 — right-angled triangles and trigonometric ratios, sine and cosine "
         "functions; pre-calculus: periodic phenomena (radians, unit circle), graphs and transformations of "
         "sine, cosine and tangent, solving trigonometric equations, inverse trigonometry; polar coordinates as "
         "an extension of orientation.",
         [Part(["ch12"], "Sine and Cosine Rules, Radians and Trigonometric Functions",
               "Sine and cosine rules · bearings · radians and the unit circle · graphs of sine, cosine and "
               "tangent · trigonometric identities and equations"),
          Part(["ch13"], "Vectors, Matrices and Orientation in Space",
               "Vectors in 2D and 3D · magnitude and direction · transformation matrices · representing motion "
               "and orientation")]),
    Unit(5, "Shaping Space: Circles, Volumes & 3D Orientation", "3 weeks",
         "Relationships", ["Space", "Measurement"],
         "Personal and cultural expression",
         "artistry, craft, creation and beauty",
         "Relationships of space and measurement enable artistry, craft and creation that express beauty through "
         "personal and cultural design.",
         "overview", "Overview Unit 5 — circle segments and sectors, volumes of 3D shapes, 3D orientation.",
         [Part(["ch10"], "Circles, Sectors, Volumes and 3D Orientation",
               "Arc length and sector area · segments · volumes of cones, spheres and composite solids · plans, "
               "nets and 3D orientation · similarity and scale in space")]),
    Unit(6, "Reasoning with Circles & Triangles", "3 weeks",
         "Logic", ["Justification", "Space"],
         "Personal and cultural expression",
         "critical literacy, languages and linguistic systems; histories of ideas, analysis and argument",
         "Logic developed through justification in space constitutes a critical language and system of analysis "
         "that allows personal and cultural expression of geometric ideas and arguments.",
         "overview", "Overview Unit 6 — using circle theorems, intersecting chords, problems involving triangles.",
         [Part(["ch11"], "Circle Theorems and Formal Deductive Proof",
               "Circle theorems I and II · cyclic quadrilaterals · alternate segment theorem · intersecting "
               "chords · formal deductive proof · triangle problems")]),
    Unit(7, "Rational Worlds: Algebraic Fractions & Functions", "3–4 weeks",
         "Form", ["Equivalence", "Models"],
         "Scientific and technical innovation",
         "systems, models and methods that produce innovative products, processes and solutions",
         "The form of equivalence, expressed through models, generates systems and methods that produce "
         "innovative solutions to complex scientific and technical problems.",
         "overview", "Overview Unit 7 — algebraic fractions, equivalent methods, rational functions; "
         "pre-calculus: rational functions (vertical, horizontal and slant asymptotes, holes, intercepts), "
         "polynomial behaviour, building and using polynomial and rational models, average and instantaneous "
         "rates of change.",
         [Part(["ch04"], "Algebraic Fractions, Quadratics and Non-Linear Systems",
               "Algebraic fractions and equivalent methods · quadratic equations and parabola models · "
               "non-linear systems"),
          Part(["ch16"], "Rates of Change and Polynomial/Rational Models",
               "Average and instantaneous rates of change · gradients of curves · polynomial and rational "
               "modelling · pre-calculus foundations")]),
    Unit(8, "Number Systems, Variation and Mathematical Models", "4 weeks",
         "Relationships", ["Change", "Models"],
         "Scientific and technical innovation",
         "the natural world and its laws; how scaling relationships govern physical systems",
         "Relationships of change, expressed as variation and power-law models, reveal the scaling laws that "
         "govern natural and engineered systems.",
         "extension", "Coherence extension: the official MYP Year 5 number strand — number systems, exponents, "
         "surds, bounds, sets, variation and power models — required before Diploma study.",
         [Part(["ch01"], "Number Systems, Exponents, Surds, Bounds and Sets",
               "Real number systems · exponents and surds · bounds and error propagation · sets and 3-set Venn "
               "diagrams"),
          Part(["ch02"], "Variation, Power Models and Dimensional Analysis",
               "Direct and inverse variation · power models kxⁿ and k/xⁿ · joint variation · dimensional "
               "analysis")]),
    Unit(9, "Inequalities and Constrained Optimization", "3 weeks",
         "Logic", ["Systems", "Models"],
         "Fairness and development",
         "modelling scarcity so that decisions about shared resources are fair and transparent",
         "Inequality systems and sign-chart logic define feasible models whose boundary vertices optimize scarce "
         "resources fairly.",
         "extension", "Coherence extension: the MYP Year 5 inequalities and linear-programming strand.",
         [Part(["ch09"], "Linear Inequalities, Linear Programming and Non-Linear Inequalities",
               "Linear and compound inequalities · linear programming · non-linear and sign-chart inequalities")]),
    Unit(10, "Statistics: Interpreting Continuous Data", "4 weeks",
         "Relationships", ["Validity", "Approximation"],
         "Globalization and sustainability",
         "data-driven decision-making for global sustainability",
         "Standard deviation, regression and normal models test the validity of statistical claims and support "
         "data-driven decisions.",
         "extension", "Coherence extension: the MYP Year 5 univariate and bivariate statistics strand.",
         [Part(["ch14"], "Continuous Data, Standard Deviation and Regression",
               "Grouped data · cumulative frequency and percentiles · standard deviation · correlation and "
               "linear regression · the normal curve")]),
    Unit(11, "The MYP Personal Project & eAssessment Mastery", "4 weeks",
         "Form", ["Models", "Validity"],
         "Personal and cultural expression",
         "entrepreneurship, practice and competency",
         "Synthesising mathematical forms into validated, personally meaningful models demonstrates creative "
         "competency in the Personal Project and the on-screen eAssessment.",
         "extension", "MYP 5 requirement: the Personal Project, plus on-screen eAssessment preparation.",
         [Part(["ch17"], "The MYP Personal Project & On-Screen eAssessment Mastery",
               "Personal Project process and criteria · eAssessment task types 1–3 · examination technique and "
               "verification")]),
]


_MAPS = {1: MYP1, 2: MYP2, 3: MYP3, 4: MYP4, 5: MYP5}


def units(level):
    return _MAPS.get(level, [])


def resequence(level, chapter_modules):
    plan, new_modules = [], []
    title_of = {m[0]: m[1] for m in chapter_modules}
    branch_of = {m[0]: m[2] for m in chapter_modules}
    for u in units(level):
        entry = {"unit": u.number, "code": u.code, "title": u.title, "duration": u.duration,
                 "key_concept": u.key_concept, "related": u.related,
                 "global_context": u.global_context, "exploration": u.exploration,
                 "soi": u.soi, "source": u.source, "provenance": u.provenance, "parts": []}
        for i, part in enumerate(u.parts, start=1):
            label = part.title if len(u.parts) == 1 else f"Part {i} \u00b7 {part.title}"
            branches = sorted({branch_of[m] for m in part.modules if m in branch_of})
            entry["parts"].append({
                "label": label, "note": part.note, "branches": branches,
                "modules": [{"module": m, "title": title_of.get(m, m),
                             "branch": branch_of.get(m, "")} for m in part.modules if m in title_of],
            })
            for m in part.modules:
                if m in title_of:
                    new_modules.append((m, title_of[m], branch_of[m]))
        plan.append(entry)
    seen = {m[0] for m in new_modules}
    for m in chapter_modules:
        if m[0] not in seen:
            new_modules.append(m)
            plan.append({"unit": 99, "code": "UX", "title": f"Additional content \u00b7 {m[1]}",
                         "duration": "", "key_concept": "", "related": [], "global_context": "",
                         "exploration": "", "soi": "", "source": "unmapped", "provenance": "",
                         "parts": [{"label": m[1], "note": "", "branches": [m[2]],
                                    "modules": [{"module": m[0], "title": m[1], "branch": m[2]}]}]})
    return new_modules, plan


def validate(level, chapter_modules):
    src = [m[0] for m in chapter_modules]
    new, plan = resequence(level, chapter_modules)
    out = [m[0] for m in new]
    problems = []
    if sorted(src) != sorted(out):
        problems.append(f"module set changed: missing={set(src) - set(out)} extra={set(out) - set(src)}")
    if len(out) != len(set(out)):
        problems.append(f"duplicate modules: {sorted({m for m in out if out.count(m) > 1})}")
    missing_new = [m for m in out if m == "chT"]
    if missing_new:
        problems.append("module 'chT' is planned in the unit map but not yet authored")
    return problems, plan
