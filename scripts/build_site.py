#!/usr/bin/env python3
"""Build the offline-first 01017 Discrete Mathematics study website.

The generator intentionally uses only the Python standard library.  It treats
the exam bank and topic notes as untrusted, concurrently-written input: an
unreadable or incomplete file produces a warning and a useful placeholder,
never a crashed build.
"""

from __future__ import annotations

import ast
import html
import json
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable, Sequence
from urllib.parse import quote, unquote, urlsplit


REPO_ROOT = Path(__file__).resolve().parents[1]

CONTROLLED_TOPICS = (
    "logic-and-proofs",
    "sets",
    "functions",
    "number-theory",
    "congruences",
    "induction-and-recursion",
    "counting",
    "binomial-theorem",
    "inclusion-exclusion",
    "relations",
    "graphs",
    "cantor-schroeder-bernstein",
    "polynomials",
    "pigeonhole",
)

# Map each controlled topic to the notebook that covers it, used by the
# exam-practice page to link straight to the relevant calculator notebook.
TOPIC_TO_NOTEBOOK: dict[str, str] = {
    "logic-and-proofs": "logic_proofs.ipynb",
    "sets": "sets_functions.ipynb",
    "functions": "sets_functions.ipynb",
    "number-theory": "number_theory.ipynb",
    "congruences": "congruences.ipynb",
    "induction-and-recursion": "induction_recursion.ipynb",
    "counting": "counting.ipynb",
    "binomial-theorem": "binomial_theorem.ipynb",
    "inclusion-exclusion": "inclusion_exclusion.ipynb",
    "relations": "relations.ipynb",
    "graphs": "graph_theory.ipynb",
    "polynomials": "polynomials.ipynb",
    "cantor-schroeder-bernstein": "01017_exam_prep.ipynb",
    "pigeonhole": "counting.ipynb",
}

TOPIC_SEARCH_ALIASES: dict[str, tuple[str, ...]] = {
    "number-theory": (
        "totient",
        "Euler phi",
        "Euler's totient",
        "prime factorization",
    ),
    "congruences": (
        "divisibility",
        "modular arithmetic",
        "Chinese remainder theorem",
    ),
    "induction-and-recursion": (
        "induction",
        "recursive definition",
        "mathematical induction",
    ),
    "counting": (
        "combinatorics",
        "permutations and combinations",
    ),
    "binomial-theorem": (
        "binomial coefficients",
        "Pascal's triangle",
    ),
    "inclusion-exclusion": (
        "inclusion exclusion",
        "principle of inclusion exclusion",
    ),
    "relations": (
        "partial order",
        "poset",
        "Hasse diagram",
    ),
    "graphs": (
        "hypercube",
        "n-cube",
        "Euler and Hamilton",
    ),
    "cantor-schroeder-bernstein": (
        "Cantor Schroeder Bernstein",
        "Cantor–Schröder–Bernstein",
        "CSB theorem",
    ),
    "polynomials": (
        "polynomial gcd",
        "Bézout coefficients",
    ),
    "pigeonhole": (
        "pigeonhole principle",
        "guaranteed collision",
    ),
}

# Which controlled topics each guided walkthrough belongs to.  Keeping the
# mapping here (rather than in the guide files) means the generator stays
# dependency-free and a guide never has to carry machine-readable metadata.
GUIDE_TOPICS: dict[str, tuple[str, ...]] = {
    "circular-seating": ("counting",),
    "euclidean-algorithm": ("number-theory", "polynomials"),
    "generalized-induction": ("induction-and-recursion",),
    "inclusion-exclusion-applications": ("inclusion-exclusion", "counting"),
    "odd-even-subsets": ("counting", "pigeonhole", "sets"),
    "partitions-in-combinatorics": ("counting",),
    "restricted-permutations": ("counting", "pigeonhole"),
}

# Which interactive simulation belongs with which guide (if any).
GUIDE_SIMULATIONS: dict[str, str] = {
    "euclidean-algorithm": "euclid",
    "odd-even-subsets": "subsets",
    "counting": "sim-circular",
    "sets": "sim-inclusion-exclusion",
}

# Titles for the standalone simulations, which carry no heading of their own.
SIMULATION_TITLES: dict[str, str] = {
    "euclid": "Extended Euclidean algorithm",
    "subsets": "Subset explorer",
    "sim-circular": "Circular arrangements — rotations &amp; reflections",
    "sim-adjacency": "Adjacency &amp; neighbour restrictions",
    "sim-derangement": "Derangements — no fixed points",
    "sim-balls-boxes": "Balls into boxes — stars &amp; bars",
    "sim-inclusion-exclusion": "Inclusion–exclusion — overlapping sets",
    "sim-probability": "Theory vs simulation",
}

SIMULATION_DESCRIPTIONS: dict[str, str] = {
    "euclid": (
        "Step through the Euclidean algorithm for any pair of integers and watch the "
        "Bézout coefficients appear."
    ),
    "subsets": (
        "Toggle the members of a set and count the subsets by size and by parity of "
        "their sum."
    ),
    "sim-circular": (
        "Seat n distinct objects around a circle. Toggle rotations and reflections to "
        "move between linear (n!), circular ((n−1)!) and bracelet ((n−1)!/2) counts."
    ),
    "sim-adjacency": (
        "Count arrangements where two specified objects are adjacent (block method) or "
        "not adjacent (complement), in a row or around a circle."
    ),
    "sim-derangement": (
        "Permutations with no fixed point: Dₙ by inclusion–exclusion, Dₙ/n! → 1/e, with "
        "fixed points highlighted."
    ),
    "sim-balls-boxes": (
        "Distribute n balls into m distinct boxes: distinguishable vs identical, empty "
        "allowed vs nonempty, stars &amp; bars."
    ),
    "sim-inclusion-exclusion": (
        "Union of 2 or 3 overlapping sets: add singles, subtract pairwise intersections, "
        "add back the triple."
    ),
    "sim-probability": (
        "Compare exact theoretical probability with a Monte Carlo simulation and watch "
        "the simulated fraction converge to theory."
    ),
}

KEY_POINTS: tuple[dict[str, object], ...] = (    {
        "topic": "logic-and-proofs",
        "title": "Logic and proofs",
        "bullets": (
            "An implication is false only when its hypothesis is true and its conclusion is false.",
            "Prove implications by contraposition; prove existence with a witness and uniqueness separately.",
            "Negate quantified statements by switching ∀ and ∃ and negating the predicate.",
        ),
    },
    {
        "topic": "sets",
        "title": "Sets",
        "bullets": (
            "Write set differences and complements carefully; an element must fail membership in the subtracted set.",
            "Use De Morgan’s laws and distributivity to simplify set expressions.",
            "A finite set with n elements has 2^n subsets, including the empty set.",
        ),
    },
    {
        "topic": "functions",
        "title": "Functions",
        "bullets": (
            "First check that every domain input has exactly one output in the stated codomain.",
            "Injectivity compares inputs with equal outputs; surjectivity checks every codomain element.",
            "In a composition f∘g, apply g first and f second.",
        ),
    },
    {
        "topic": "number-theory",
        "title": "Number theory",
        "bullets": (
            "Euclid’s algorithm repeatedly replaces (a,b) by (b,a mod b) without changing the gcd.",
            "Bézout’s identity expresses gcd(a,b) as an integer linear combination sa+tb.",
            "For a product of distinct primes p and q, the totient is φ(pq)=(p−1)(q−1).",
        ),
    },
    {
        "topic": "congruences",
        "title": "Congruences",
        "bullets": (
            "The inverse of a modulo n exists exactly when gcd(a,n)=1.",
            "For ax≡b (mod n), a solution exists exactly when gcd(a,n) divides b; reduce the modulus after division.",
            "The Chinese remainder theorem applies directly to pairwise-coprime moduli.",
        ),
    },
    {
        "topic": "induction-and-recursion",
        "title": "Induction and recursion",
        "bullets": (
            "Induction needs a base case, a precise induction hypothesis, and one deduction that uses it.",
            "For recursive definitions, check the base values and make sure each rule reduces the argument.",
            "Distinguish a recurrence from a closed form; a closed form must reproduce every initial value.",
        ),
    },
    {
        "topic": "counting",
        "title": "Counting",
        "bullets": (
            "Choose the counting model first: ordered or unordered, with or without repetition, and whether objects are distinct.",
            "For circular arrangements, fix one object before arranging the others; divide by rotational symmetry.",
            "Use inclusion–exclusion for “at least one” events and subtract the overlap counted more than once.",
        ),
    },
    {
        "topic": "binomial-theorem",
        "title": "Binomial theorem",
        "bullets": (
            "In (x+y)^n, the general term is binom(n,k)x^(n-k)y^k; track the index carefully.",
            "For a selected monomial, solve the exponent equations for every variable and check that the indices are valid.",
            "Remember the binomial coefficient factor when extracting a coefficient from a non-unit factor.",
        ),
    },
    {
        "topic": "inclusion-exclusion",
        "title": "Inclusion–exclusion",
        "bullets": (
            "Subtract pairwise intersections, add triple intersections, and continue with alternating signs.",
            "For “none of the properties,” subtract the union from the size of the whole universe.",
            "The number of onto functions from an m-element set to an n-element set is Σj(−1)^j C(n,j)(n−j)^m.",
        ),
    },
    {
        "topic": "relations",
        "title": "Relations",
        "bullets": (
            "Check reflexivity on the full set, symmetry on every related pair, and transitivity on every composable pair.",
            "An equivalence relation is exactly reflexive, symmetric, and transitive; a partial order is reflexive, antisymmetric, and transitive.",
            "A Hasse diagram omits loops and every relation already implied by transitivity.",
        ),
    },
    {
        "topic": "graphs",
        "title": "Graphs",
        "bullets": (
            "For a hypercube Q_n, there are 2^n vertices, n·2^(n−1) edges, and every vertex has degree n.",
            "Check bipartite degree sequences with equal sums, degree bounds, and the Gale–Ryser conditions.",
            "A graph is Hamiltonian when it contains a cycle through every vertex exactly once.",
        ),
    },
    {
        "topic": "cantor-schroeder-bernstein",
        "title": "Cantor–Schröder–Bernstein",
        "bullets": (
            "If injections f:A→B and g:B→A exist, then a bijection A→B exists.",
            "Build the bijection by layers: elements outside g(B) use f, while later layers use the inverse of g.",
            "The theorem is constructive; verify the final map is both well defined and one-to-one.",
        ),
    },
    {
        "topic": "polynomials",
        "title": "Polynomials",
        "bullets": (
            "The polynomial Euclidean algorithm divides by the current remainder and keeps the last nonzero remainder.",
            "Track Bézout coefficients to obtain gcd(f,g)=s·f+t·g.",
            "Normalize the displayed gcd to be monic, and scale s and t consistently.",
        ),
    },
    {
        "topic": "pigeonhole",
        "title": "Pigeonhole and extremal cases",
        "bullets": (
            "Count pigeons and holes before choosing a conclusion; “at least one” needs more pigeons than holes.",
            "For a guaranteed pair, describe the largest collection that still avoids the desired configuration.",
            "Sharpness examples matter: show that the bound can be attained without the desired outcome.",
        ),
    },
)


@dataclass
class QuestionPart:
    label: str
    options: list[str] = field(default_factory=list)
    correct_option: str | None = None
    solution: list[str] = field(default_factory=list)


@dataclass
class Question:
    id: str
    number: int
    statement: str
    options: list[str] = field(default_factory=list)
    correct_answer: str | None = None
    solution: list[str] = field(default_factory=list)
    parts: list[QuestionPart] = field(default_factory=list)
    calculator: str | None = None
    tags: list[str] = field(default_factory=list)
    topic: list[str] = field(default_factory=list)
    difficulty: str = "medium"


@dataclass
class Exam:
    exam_id: str
    title: str
    term: str = ""
    source: str = ""
    answer_key_note: str = ""
    questions: list[Question] = field(default_factory=list)
    source_path: str = ""


@dataclass
class Topic:
    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""
    is_placeholder: bool = False


@dataclass
class Guide:
    """A guided walkthrough: one problem type, worked in full."""

    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""
    topics: list[str] = field(default_factory=list)
    simulation: str = ""


@dataclass
class Cheatsheet:
    """A one-page topic cheatsheet from ``content/cheatsheets``."""

    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""


@dataclass
class Derivation:
    """A worked derivation (identity/theorem proof) from ``content/derivations``."""

    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""


@dataclass
class FormulaExplorer:
    """A formula-explorer reference page from ``content/formula-explorer``."""

    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""


@dataclass
class Workthrough:
    """A guided workthrough for a single exam question from ``content/workthroughs``."""

    slug: str
    title: str
    markdown: str
    html: str = ""
    source_path: str = ""
    question_id: str = ""


@dataclass
class Simulation:
    """A self-contained interactive HTML page under ``content/simulations``."""

    slug: str
    title: str
    description: str
    source_path: str = ""
    html: str = ""


@dataclass
class BuildSummary:
    exams: int
    topics: int
    questions: int
    search_records: int
    guides: int = 0
    simulations: int = 0
    cheatsheets: int = 0
    workthroughs: int = 0
    warnings: list[str] = field(default_factory=list)

    @property
    def exam_count(self) -> int:
        return self.exams

    @property
    def topic_count(self) -> int:
        return self.topics

    @property
    def guide_count(self) -> int:
        return self.guides

    @property
    def simulation_count(self) -> int:
        return self.simulations


def _clean_text(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    return str(value).strip()


def _string_list(value: object) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value.strip()] if value.strip() else []
    if isinstance(value, Sequence):
        return [_clean_text(item) for item in value if _clean_text(item)]
    return []


def _safe_slug(value: str, fallback: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip()).strip("-.")
    return slug or fallback


def load_exams(content_dir: Path) -> tuple[list[Exam], list[str]]:
    """Load all exam JSON files, retaining a page for partial/malformed files."""
    exams: list[Exam] = []
    warnings: list[str] = []
    exam_dir = (
        content_dir
        if content_dir.name == "exams" or any(content_dir.glob("*.json"))
        else content_dir / "exams"
    )
    if not exam_dir.exists():
        warnings.append("content/exams does not exist; no exam pages were loaded")
        return exams, warnings

    for path in sorted(exam_dir.glob("*.json"), key=lambda item: item.name):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            warnings.append(f"Using placeholder for unreadable exam {path.name}: {exc}")
            stem = _safe_slug(path.stem, "exam")
            exams.append(
                Exam(
                    exam_id=stem,
                    title=f"Exam {stem.upper()} (content pending)",
                    source_path=path.name,
                )
            )
            continue

        if not isinstance(payload, dict):
            warnings.append(
                f"Using placeholder for exam {path.name}: top-level JSON must be an object"
            )
            exams.append(
                Exam(
                    exam_id=_safe_slug(path.stem, "exam"),
                    title=f"Exam {path.stem.upper()} (content pending)",
                    source_path=path.name,
                )
            )
            continue

        declared_exam_id = _safe_slug(_clean_text(payload.get("exam_id")), path.stem)
        exam_id = _safe_slug(path.stem, path.stem)
        if declared_exam_id != exam_id:
            warnings.append(
                f"Exam {path.name} declares exam_id {declared_exam_id!r}; "
                f"using the filename id {exam_id!r} for links and anchors"
            )
        questions: list[Question] = []
        raw_questions = payload.get("questions")
        if not isinstance(raw_questions, list):
            warnings.append(f"Exam {path.name} has no usable questions list")
            raw_questions = []

        for index, raw_question in enumerate(raw_questions, start=1):
            if not isinstance(raw_question, dict):
                warnings.append(f"Skipping non-object question {index} in {path.name}")
                continue
            number_value = raw_question.get("number", index)
            try:
                number = int(number_value)
            except (TypeError, ValueError):
                number = index
                warnings.append(f"Question {index} in {path.name} has an invalid number")
            question_id = _clean_text(raw_question.get("id")) or f"{exam_id}-q{number}"
            if question_id != _clean_text(raw_question.get("id")):
                warnings.append(
                    f"Question {number} in {path.name} is missing an id; using {question_id}"
                )
            statement = _clean_text(raw_question.get("statement"))
            solution = _string_list(raw_question.get("solution"))
            correct_answer = raw_question.get("correct_answer")
            correct_text = None if correct_answer is None else _clean_text(correct_answer)
            missing_fields = []
            if not statement:
                missing_fields.append("statement")
            if not correct_text:
                missing_fields.append("correct_answer")
            if not solution:
                missing_fields.append("solution")
            if missing_fields:
                warnings.append(
                    f"Skipping incomplete question {question_id} in {path.name}: "
                    f"missing {', '.join(missing_fields)}"
                )
                continue
            difficulty = _clean_text(raw_question.get("difficulty")).lower()
            if difficulty not in {"easy", "medium", "hard"}:
                if difficulty:
                    warnings.append(
                        f"Question {question_id} in {path.name} has invalid difficulty {difficulty!r}"
                    )
                difficulty = "medium"

            parts: list[QuestionPart] = []
            raw_parts = raw_question.get("parts")
            if isinstance(raw_parts, list):
                for part_index, raw_part in enumerate(raw_parts, start=1):
                    if not isinstance(raw_part, dict):
                        warnings.append(
                            f"Skipping non-object part {part_index} in question {question_id}"
                        )
                        continue
                    part_correct = raw_part.get("correct_option")
                    parts.append(
                        QuestionPart(
                            label=_clean_text(raw_part.get("label")) or f"Part {part_index}",
                            options=_string_list(raw_part.get("options")),
                            correct_option=(
                                None if part_correct is None else _clean_text(part_correct)
                            ),
                            solution=_string_list(raw_part.get("solution")),
                        )
                    )

            questions.append(
                Question(
                    id=question_id,
                    number=number,
                    statement=statement,
                    options=_string_list(raw_question.get("options")),
                    correct_answer=correct_text,
                    solution=solution,
                    parts=parts,
                    calculator=_clean_text(raw_question.get("calculator")) or None,
                    tags=_string_list(raw_question.get("tags")),
                    topic=_string_list(raw_question.get("topic")),
                    difficulty=difficulty,
                )
            )

        exams.append(
            Exam(
                exam_id=exam_id,
                title=_clean_text(payload.get("title")) or f"01017 Exam {exam_id.upper()}",
                term=_clean_text(payload.get("term")),
                source=_clean_text(payload.get("source")),
                answer_key_note=_clean_text(payload.get("answer_key_note")),
                questions=questions,
                source_path=path.name,
            )
        )
    return exams, warnings


def load_topics(content_dir: Path) -> tuple[list[Topic], list[str]]:
    """Load topic notes and create stable placeholders for missing topics."""
    warnings: list[str] = []
    topics: list[Topic] = []
    topic_dir = content_dir / "topics"
    if not topic_dir.exists():
        warnings.append("content/topics does not exist; only placeholder topics were created")

    markdown_by_slug: dict[str, tuple[str, str]] = {}
    if topic_dir.exists():
        for path in sorted(topic_dir.glob("*.md"), key=lambda item: item.name):
            slug = _safe_slug(path.stem, path.stem)
            try:
                markdown = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                warnings.append(f"Skipping unreadable topic {path.name}: {exc}")
                continue
            if not markdown.strip():
                warnings.append(f"Topic {path.name} is empty; using a placeholder")
            markdown_by_slug[slug] = (markdown, str(path.relative_to(content_dir.parent)))

    all_slugs = sorted(set(CONTROLLED_TOPICS) | set(markdown_by_slug))
    for slug in all_slugs:
        markdown, source_path = markdown_by_slug.get(slug, ("", ""))
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        if heading_match:
            title = _clean_text(heading_match.group(1))
        else:
            title = slug.replace("-", " ").title()
        if not markdown:
            markdown = (
                f"# {title}\n\n"
                "This topic guide is being prepared. The exam pages and global search "
                "remain available while the notes are added.\n"
            )
            warnings.append(f"Created placeholder topic page for {slug}")
        topics.append(
            Topic(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=source_path,
                is_placeholder=not source_path,
            )
        )
    return topics, warnings


def load_guides(content_dir: Path) -> tuple[list[Guide], list[str]]:
    """Load the guided walkthroughs from ``content/guides``."""
    warnings: list[str] = []
    guides: list[Guide] = []
    guide_dir = content_dir / "guides"
    if not guide_dir.exists():
        warnings.append("content/guides does not exist; no guided walkthroughs were built")
        return guides, warnings

    for path in sorted(guide_dir.glob("*.md"), key=lambda item: item.name):
        slug = _safe_slug(path.stem, path.stem)
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable guide {path.name}: {exc}")
            continue
        if not markdown.strip():
            warnings.append(f"Guide {path.name} is empty; skipping it")
            continue
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        if heading_match:
            title = _clean_text(heading_match.group(1))
        else:
            title = slug.replace("-", " ").title()
        topics = [
            topic for topic in GUIDE_TOPICS.get(slug, ()) if topic in CONTROLLED_TOPICS
        ]
        guides.append(
            Guide(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=str(path.relative_to(content_dir.parent)),
                topics=topics,
                simulation=GUIDE_SIMULATIONS.get(slug, ""),
            )
        )
    return guides, warnings


def load_simulations(content_dir: Path) -> tuple[list[Simulation], list[str]]:
    """Load the standalone interactive simulations from ``content/simulations``."""
    warnings: list[str] = []
    simulations: list[Simulation] = []
    simulation_dir = content_dir / "simulations"
    if not simulation_dir.exists():
        warnings.append("content/simulations does not exist; no simulations were built")
        return simulations, warnings

    for path in sorted(simulation_dir.glob("*.html"), key=lambda item: item.name):
        slug = _safe_slug(path.stem, path.stem)
        try:
            markup = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable simulation {path.name}: {exc}")
            continue
        title_match = re.search(
            r"<title[^>]*>(.*?)</title>", markup, re.IGNORECASE | re.DOTALL
        )
        heading_match = re.search(
            r"<h1[^>]*>(.*?)</h1>", markup, re.IGNORECASE | re.DOTALL
        )
        raw_title = ""
        for candidate in (title_match, heading_match):
            if candidate:
                raw_title = _clean_text(re.sub(r"<[^>]+>", "", candidate.group(1)))
                if raw_title:
                    break
        title = raw_title or SIMULATION_TITLES.get(slug, slug.replace("-", " ").title())
        simulations.append(
            Simulation(
                slug=slug,
                title=title,
                description=SIMULATION_DESCRIPTIONS.get(
                    slug, "Interactive simulation for the 01017 course material."
                ),
                source_path=str(path.relative_to(content_dir.parent)),
                html=markup,
            )
        )
    return simulations, warnings


def load_cheatsheets(content_dir: Path) -> tuple[list[Cheatsheet], list[str]]:
    """Load the topic cheatsheets from ``content/cheatsheets``.

    Unlike topics, no placeholder pages are created: only existing markdown
    files become pages, so a missing cheatsheet simply means no page.
    """
    warnings: list[str] = []
    cheatsheets: list[Cheatsheet] = []
    cheatsheet_dir = content_dir / "cheatsheets"
    if not cheatsheet_dir.exists():
        warnings.append("content/cheatsheets does not exist; no cheatsheets were built")
        return cheatsheets, warnings

    for path in sorted(cheatsheet_dir.glob("*.md"), key=lambda item: item.name):
        slug = _safe_slug(path.stem, path.stem)
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable cheatsheet {path.name}: {exc}")
            continue
        if not markdown.strip():
            warnings.append(f"Cheatsheet {path.name} is empty; skipping it")
            continue
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        if heading_match:
            title = _clean_text(heading_match.group(1))
        else:
            title = slug.replace("-", " ").title()
        cheatsheets.append(
            Cheatsheet(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=str(path.relative_to(content_dir.parent)),
            )
        )
    return cheatsheets, warnings


def load_workthroughs(content_dir: Path) -> tuple[list[Workthrough], list[str]]:
    """Load the guided workthroughs from ``content/workthroughs``.

    Each file is named ``<exam_id>-q<number>.md`` (for example ``e24-q4.md``)
    and its stem doubles as the question id it guides.
    """
    warnings: list[str] = []
    workthroughs: list[Workthrough] = []
    workthrough_dir = content_dir / "workthroughs"
    if not workthrough_dir.exists():
        warnings.append("content/workthroughs does not exist; no workthroughs were built")
        return workthroughs, warnings

    for path in sorted(workthrough_dir.glob("*.md"), key=lambda item: item.name):
        slug = _safe_slug(path.stem, path.stem)
        question_id = path.stem
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable workthrough {path.name}: {exc}")
            continue
        if not markdown.strip():
            warnings.append(f"Workthrough {path.name} is empty; skipping it")
            continue
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        if heading_match:
            title = _clean_text(heading_match.group(1))
        else:
            title = f"Guided workthrough: {question_id}"
        workthroughs.append(
            Workthrough(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=str(path.relative_to(content_dir.parent)),
                question_id=question_id,
            )
        )
    return workthroughs, warnings


def load_derivations(content_dir: Path) -> tuple[list[Derivation], list[str]]:
    """Load derivation markdown files from ``content/derivations``."""
    warnings: list[str] = []
    derivations: list[Derivation] = []
    derivations_dir = content_dir / "derivations"
    if not derivations_dir.exists():
        return derivations, warnings
    for path in sorted(derivations_dir.glob("*.md")):
        slug = path.stem
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable derivation {path.name}: {exc}")
            continue
        if not markdown.strip():
            warnings.append(f"Derivation {path.name} is empty; skipping it")
            continue
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        title = _clean_text(heading_match.group(1)) if heading_match else slug.replace("-", " ").title()
        derivations.append(
            Derivation(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=str(path.relative_to(content_dir.parent)),
            )
        )
    return derivations, warnings


def load_formula_explorer(content_dir: Path) -> tuple[list[FormulaExplorer], list[str]]:
    """Load formula-explorer markdown files from ``content/formula-explorer``."""
    warnings: list[str] = []
    pages: list[FormulaExplorer] = []
    fe_dir = content_dir / "formula-explorer"
    if not fe_dir.exists():
        return pages, warnings
    for path in sorted(fe_dir.glob("*.md")):
        slug = path.stem
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Skipping unreadable formula-explorer {path.name}: {exc}")
            continue
        if not markdown.strip():
            warnings.append(f"Formula-explorer {path.name} is empty; skipping it")
            continue
        heading_match = re.search(r"^#\s+(.+?)\s*$", markdown, re.MULTILINE)
        title = _clean_text(heading_match.group(1)) if heading_match else slug.replace("-", " ").title()
        pages.append(
            FormulaExplorer(
                slug=slug,
                title=title,
                markdown=markdown,
                source_path=str(path.relative_to(content_dir.parent)),
            )
        )
    return pages, warnings


def load_curriculum_map(content_dir: Path) -> tuple[dict[str, object], list[str]]:
    """Load the course week plan from ``data/curriculum_mapping/curriculum.json``."""
    warnings: list[str] = []
    path = content_dir.parent / "data" / "curriculum_mapping" / "curriculum.json"
    if not path.exists():
        warnings.append(
            f"Curriculum data missing: {path}; curriculum map page will be empty"
        )
        return {}, warnings
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        warnings.append(f"Using empty curriculum map: {path} is unreadable: {exc}")
        return {}, warnings
    if not isinstance(payload, dict):
        warnings.append(f"Curriculum data {path.name}: top-level JSON must be an object")
        return {}, warnings
    return payload, warnings


def load_problem_types(content_dir: Path) -> tuple[list[dict[str, object]], list[str]]:
    """Load the problem-type taxonomy from ``data/problem_database/problem_types.json``."""
    warnings: list[str] = []
    path = content_dir.parent / "data" / "problem_database" / "problem_types.json"
    if not path.exists():
        warnings.append(
            f"Problem types data missing: {path}; problem types page will be empty"
        )
        return [], warnings
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        warnings.append(f"Using empty problem types: {path} is unreadable: {exc}")
        return [], warnings
    if not isinstance(payload, dict):
        warnings.append(f"Problem types data {path.name}: top-level JSON must be an object")
        return [], warnings
    problem_types = payload.get("problem_types", [])
    if not isinstance(problem_types, list):
        warnings.append(f"Problem types data {path.name}: 'problem_types' must be a list")
        return [], warnings
    return problem_types, warnings


def _read_text_file(path: Path) -> tuple[str, list[str]]:
    """Read a text file, returning its contents and any read warnings."""
    warnings: list[str] = []
    try:
        return path.read_text(encoding="utf-8"), warnings
    except (OSError, UnicodeError) as exc:
        warnings.append(f"Could not read {path}: {exc}")
        return "", warnings


def _extract_headings(markdown_text: str) -> list[tuple[int, str]]:
    """Return (level, text) pairs for every ATX heading in *markdown_text*."""
    headings: list[tuple[int, str]] = []
    for line in markdown_text.splitlines():
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            level = len(match.group(1))
            text = _clean_text(match.group(2))
            if text:
                headings.append((level, text))
    return headings


def _repair_simulation_markup(markup: str) -> str:
    """Close omitted ``div`` elements in standalone simulation markup.

    The simulations are copied verbatim from their content sources. A missing
    closing ``div`` in one of those standalone documents would otherwise make
    the generated site structurally invalid. Script and style bodies are
    excluded from the count because they may contain literal ``<div>`` text.
    """
    structural_markup = re.sub(
        r"<(script|style)\b[^>]*>.*?</\1\s*>",
        "",
        markup,
        flags=re.IGNORECASE | re.DOTALL,
    )
    opening_divs = len(re.findall(r"<div\b", structural_markup, flags=re.IGNORECASE))
    closing_divs = len(
        re.findall(r"</div\s*>", structural_markup, flags=re.IGNORECASE)
    )
    missing_divs = opening_divs - closing_divs
    if missing_divs <= 0:
        return markup

    body_end = list(re.finditer(r"</body\s*>", markup, flags=re.IGNORECASE))
    if not body_end:
        return markup + ("</div>\n" * missing_divs)
    insertion_point = body_end[-1].start()
    return (
        markup[:insertion_point]
        + ("</div>\n" * missing_divs)
        + markup[insertion_point:]
    )


_INLINE_TOKEN_RE = re.compile(
    r"(?P<ticks>`+)(?P<code>.*?)(?P=ticks)|"
    r"(?P<math>"
    r"\$\$.*?\$\$|"
    r"\$(?!\$).*?\$|"
    r"\\\(.+?\\\)|"
    r"\\\[.+?\\\]|"
    r"\\begin\{array\}(?:\{[^{}]*\})?.*?\\end\{array\}"
    r")",
    re.DOTALL,
)

_RAW_LATEX_COMMAND_RE = re.compile(r"\\(?:[A-Za-z]+|.)")

# Placeholder tokens emitted by _INLINE_TOKEN_RE (code spans and $...$ math).
_TOKEN_RE = re.compile(r"\ue000\d+\ue001")


def _is_mostly_math(line: str) -> bool:
    """Decide whether a line is safe to render wholesale as a math span.

    A line qualifies when it is short and, after stripping LaTeX commands,
    braces, digits, spaces and common math punctuation, little or no prose
    remains.  This keeps lines such as prose containing a LaTeX command symbol
    embedded in a sentence from being swallowed into a corrupting math span.
    """
    if len(line) > 80:
        return False
    # Remove LaTeX commands and everything that is not a letter; what remains
    # is prose.  Little or no prose means the line is mostly math.
    without = re.sub(r"\\[A-Za-z]+|[^A-Za-z]", "", line)
    prose = without.strip()
    if not prose:
        return True
    return len(prose) <= max(2, len(line) // 4)


# Cache of heading-anchor ID sets per source page, used to validate fragment
# links in rewritten content. Keyed by (content_dir, subdir, slug,
# strip_leading_digits).
_heading_ids_cache: dict[tuple[str, str, str, bool], set[str]] = {}


def _page_heading_ids(
    content_dir: Path,
    subdir: str,
    slug: str,
    strip_leading_digits: bool = False,
) -> set[str]:
    """Return the set of heading anchor IDs for a source markdown page.

    Headings are slugified the same way ``MarkdownRenderer`` slugifies them, so
    the returned IDs match the ``id`` attributes on the generated HTML page.
    """
    key = (str(content_dir), subdir, slug, strip_leading_digits)
    if key in _heading_ids_cache:
        return _heading_ids_cache[key]
    path = content_dir / subdir / f"{slug}.md"
    ids: set[str] = set()
    if path.exists():
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            text = ""
        for line in text.splitlines():
            stripped = line.strip()
            m = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", stripped)
            if m:
                ids.add(_slugify_heading(m.group(2), strip_leading_digits=strip_leading_digits) or "section")
    _heading_ids_cache[key] = ids
    return ids


def _rewrite_content_links(
    content: str,
    content_dir: Path | None = None,
    warnings: list[str] | None = None,
    page_title: str = "",
) -> str:
    """Rewrite content Relative links to real site pages.

    Cheatsheets store Related items as ``/topics/<slug>/``, ``/guides/<slug>/``,
    ``/exams/`` and ``/calculators/`` inside ``<code>`` spans. Workthroughs and
    guides store them as markdown links to ``../topics/<slug>.md``,
    ``../cheatsheets/<slug>.md``, ``../workthroughs/<qid>.md``,
    ``../guides/<slug>.md`` and ``./<slug>.md`` (sibling guide). All are rewritten
    to the generated pages.

    Cheatsheet/workthrough/guide pages live in ``pages/`` (depth 1), so topic and
    guide targets are siblings (plain ``topic-<slug>.html``), while ``exams`` and
    ``calculators`` live at the site root (``../exams.html``).

    Any ``../…md`` target that does not correspond to a real content file is
    reported through *warnings* and left unrewritten (it will surface as a broken
    link in ``validate_site``) rather than silently linked.
    """

    def repl(match: re.Match[str]) -> str:
        whole, inner = match.group(0), match.group(1)
        if inner.startswith("/topics/") and inner.endswith("/"):
            slug = inner[len("/topics/"):-1]
            return f'<a href="../pages/topic-{html.escape(slug, quote=True)}.html">{html.escape(whole)}</a>'
        if inner.startswith("/guides/") and inner.endswith("/"):
            slug = inner[len("/guides/"):-1]
            return f'<a href="../pages/guide-{html.escape(slug, quote=True)}.html">{html.escape(whole)}</a>'
        if inner == "/exams/":
            return f'<a href="../exams.html">{html.escape(whole)}</a>'
        if inner == "/calculators/":
            return f'<a href="../calculators.html">{html.escape(whole)}</a>'
        return whole

    content = re.sub(
        r"<code>(/topics/[^/]+/|/guides/[^/]+/|/exams/|/calculators/)</code>",
        repl,
        content,
    )
    # Markdown has already been rendered to HTML, so Related links are now
    # <a href="../topics/<slug>.md">…</a> tags (not [text](url) markdown).
    # (pattern, output filename prefix, content subdirectory used to verify the target)
    link_patterns = (
        (r'<a href="\.\./topics/([^./]+)\.md">(.+?)</a>', "../pages/topic-", "topics"),
        (r'<a href="\.\./cheatsheets/([^./]+)\.md">(.+?)</a>', "../pages/cheatsheet-", "cheatsheets"),
        (r'<a href="\.\./workthroughs/([^./]+)\.md">(.+?)</a>', "../pages/workthrough-", "workthroughs"),
        (r'<a href="\.\./guides/([^./]+)\.md">(.+?)</a>', "../pages/guide-", "guides"),
        # Derivations and formula explorer live in subdirectories at the site
        # root; from pages/ (depth 1) they are reached as
        # ../derivations/<slug>.html and ../formula-explorer/<slug>.html,
        # optionally with a fragment.  Group 2 is an optional fragment, group 3
        # is the link text.
        (r'<a href="\.\./derivations/([^./#]+)\.md(#.+)?">(.+?)</a>', "../derivations/", "derivations"),
        (r'<a href="\.\./formula-explorer/([^./#]+)\.md(#.+)?">(.+?)</a>', "../formula-explorer/", "formula-explorer"),
        (r'<a href="\./([^./]+)\.md">(.+?)</a>', "guide-", "guides"),
        # Relative workthrough links without a ./ or ../ prefix (e.g.
        # "sample2011-q2.md") point to sibling workthroughs in the same exam.
        (r'<a href="([^./][^"]*?)\.md">(.+?)</a>', "workthrough-", "workthroughs"),
    )
    for pattern, output_prefix, subdir in link_patterns:

        def make_repl(output_prefix: str = output_prefix, subdir: str = subdir):
            def repl2(match: re.Match[str]) -> str:
                slug = match.group(1)
                # Derivations/formula-explorer capture (slug, fragment, text);
                # everything else captures (slug, text).
                if match.lastindex == 3:
                    fragment = match.group(2) or ""
                    text = match.group(3)
                else:
                    fragment = ""
                    text = match.group(2)
                if content_dir is not None and not (
                    content_dir / subdir / f"{slug}.md"
                ).exists():
                    if warnings is not None:
                        warnings.append(
                            f"{page_title}: content link target missing: "
                            f"../{subdir}/{slug}.md (no such content file); "
                            "link left unrewritten"
                        )
                    return match.group(0)
                if (
                    content_dir is not None
                    and match.lastindex == 3
                    and fragment
                ):
                    # Validate the fragment against the target page's heading
                    # anchor IDs so dangling fragment links surface as warnings
                    # (and are caught by validate_site once rewritten to .html).
                    strip = subdir == "formula-explorer"
                    page_ids = _page_heading_ids(
                        content_dir, subdir, slug, strip_leading_digits=strip
                    )
                    if fragment not in page_ids and warnings is not None:
                        warnings.append(
                            f"{page_title}: content link fragment missing: "
                            f"../{subdir}/{slug}.md#{fragment} "
                            "(no heading with that anchor id)"
                        )
                return (
                    f'<a href="{output_prefix}{html.escape(slug, quote=True)}.html{fragment}">'
                    f"{text}</a>"
                )
            return repl2

        content = re.sub(pattern, make_repl(), content)
    return content


def _replace_pmod(match: re.Match[str]) -> str:
    parenthesized_modulus = match.group("parenthesized")
    if parenthesized_modulus is not None:
        return f"(mod {parenthesized_modulus}"
    return f" mod {match.group('plain')}"


_MATH_REPLACEMENTS = (
    (r"\\not\\mid", "∤"),
    (r"\\not\\equiv", "≢"),
    (r"\\not\\subseteq", "≉"),
    (r"\\nmid\b", "∤"),
    (r"\\binom\s*([0-9]+)\s*([0-9]+)", r"C(\1,\2)"),
    (r"\\binom\s*([A-Za-z])\s+([A-Za-z])", r"C(\1,\2)"),
    (r"\\binom\s*([A-Za-z])\s*([A-Za-z])", r"C(\1,\2)"),
    (r"\\cdots\b", "⋯"),
    (r"\\ldots\b", "…"),
    (r"\\vdots\b", "⋮"),
    (r"\\ddots\b", "⋱"),
    (r"\\mathbb\{R\}", "ℝ"),
    (r"\\mathbb\{Z\}", "ℤ"),
    (r"\\mathbb\{N\}", "ℕ"),
    (r"\\mathbb\{Q\}", "ℚ"),
    (r"\\operatorname\{lcm\}", "lcm"),
    (r"\\operatorname\{gcd\}", "gcd"),
    (r"\\pmod\s*\{([^{}]+)\}", r" mod \1"),
    (
        r"\(\s*\\pmod\s*(?P<parenthesized>[A-Za-z0-9]+)|"
        r"\\pmod\s*(?P<plain>[A-Za-z0-9]+)",
        _replace_pmod,
    ),
    (r"\\bmod\b", " mod "),
    (r"\\text\{([^{}]+)\}", r"\1"),
    (r"\\left\b", ""),
    (r"\\right\b", ""),
    (r"\\times\b", "×"),
    (r"\\cdot\b", "·"),
    (r"\\sum\b", "∑"),
    (r"\\prod\b", "∏"),
    (r"\\int\b", "∫"),
    (r"\\oint\b", "∮"),
    (r"\\div\b", "÷"),
    (r"\\pm\b", "±"),
    (r"\\mp\b", "∓"),
    (r"\\ast\b", "∗"),
    (r"\\star\b", "★"),
    (r"\\circ\b", "∘"),
    (r"\\bullet\b", "•"),
    (r"\\oplus\b", "⊕"),
    (r"\\otimes\b", "⊗"),
    (r"\\odot\b", "⊙"),
    (r"\\mid\b", "∣"),
    (r"\\parallel\b", "∥"),
    (r"\\perp\b", "⊥"),
    (r"\\gcd\b", "gcd"),
    (r"\\equiv\b", "≡"),
    (r"\\approx\b", "≈"),
    (r"\\cong\b", "≅"),
    (r"\\sim\b", "∼"),
    (r"\\preceq\b", "⪯"),
    (r"\\succeq\b", "⪰"),
    (r"\\prec\b", "≺"),
    (r"\\succ\b", "≻"),
    (r"\\leq\b", "≤"),
    (r"\\le\b", "≤"),
    (r"\\geq\b", "≥"),
    (r"\\ge\b", "≥"),
    (r"\\neg\b", "¬"),
    (r"\\neq\b", "≠"),
    (r"\\ne\b", "≠"),
    (r"\\in\b", "∈"),
    (r"\\notin\b", "∉"),
    (r"\\subseteq\b", "⊆"),
    (r"\\subsetneq\b", "⊊"),
    (r"\\subset\b", "⊂"),
    (r"\\supseteq\b", "⊇"),
    (r"\\supset\b", "⊃"),
    (r"\\bigcup\b", "∪"),
    (r"\\bigcap\b", "∩"),
    (r"\\cup\b", "∪"),
    (r"\\cap\b", "∩"),
    (r"\\setminus\b", "∖"),
    (r"\\varnothing\b", "∅"),
    (r"\\emptyset\b", "∅"),
    (r"\\forall\b", "∀"),
    (r"\\exists\b", "∃"),
    (r"\\land\b", "∧"),
    (r"\\wedge\b", "∧"),
    (r"\\lor\b", "∨"),
    (r"\\vee\b", "∨"),
    (r"\\lnot\b", "¬"),
    (r"\\top\b", "⊤"),
    (r"\\bot\b", "⊥"),
    (r"\\Rightarrow\b", "⇒"),
    (r"\\implies\b", "⇒"),
    (r"\\rightarrowp\b", "→p"),
    (r"\\rightarrow\b", "→"),
    (r"\\xrightarrow\b", "→"),
    (r"\\xRightarrow\b", "⇒"),
    (r"\\to\b", "→"),
    (r"\\leftarrow\b", "←"),
    (r"\\leftrightarrow\b", "↔"),
    (r"\\Leftrightarrow\b", "⇔"),
    (r"\\iff\b", "⟺"),
    (r"\\mapsto\b", "↦"),
    (r"\\lfloor\b", "⌊"),
    (r"\\rfloor\b", "⌋"),
    (r"\\lceil\b", "⌈"),
    (r"\\rceil\b", "⌉"),
    (r"\\langle\b", "⟨"),
    (r"\\rangle\b", "⟩"),
    (r"\\lvert\b", "|"),
    (r"\\rvert\b", "|"),
    (r"\\\|", "‖"),
    (r"\\[,;:!]", " "),
    (r"\\therefore\b", "∴"),
    (r"\\because\b", "∵"),
    (r"\\angle\b", "∠"),
    (r"\\triangle\b", "△"),
    (r"\\square\b", "□"),
    (r"\\blacksquare\b", "■"),
    (r"\\checkmark\b", "✓"),
    (r"\\models\b", "⊨"),
    (r"\\infty\b", "∞"),
    (r"\\Omega\b", "Ω"),
    (r"\\phi\b", "φ"),
    (r"\\pi\b", "π"),
    (r"\\deg\b", "°"),
    # LaTeX spacing commands: render as plain spaces rather than leaking the
    # backslash into the visible text.
    (r"\\,", " "),
    (r"\\;", " "),
    (r"\\:", " "),
    (r"\\!", ""),
    (r"\\ ", " "),
    # Escaped punctuation and a few common word commands.
    (r"\\#", "#"),
    (r"\\%", "%"),
    (r"\\\+", "+"),
    (r"\\iff\b", "⇔"),
    (r"\\implies\b", "⟹"),
    (r"\\impliedby\b", "⟸"),
    (r"\\qquad\b", "  "),
    (r"\\quad\b", " "),
    (r"\\\{", "{"),
    (r"\\\}", "}"),
)


def _matching_brace(source: str, opening_index: int) -> int | None:
    depth = 0
    for index in range(opening_index, len(source)):
        character = source[index]
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return index
    return None


def _expand_math_constructs(source: str, depth: int = 0) -> str:
    """Expand common nested LaTeX constructs into readable offline notation."""
    if depth >= 8:
        return source

    pair_commands = ("dfrac", "frac", "tfrac", "binom")
    while True:
        match = re.search(r"\\(" + "|".join(pair_commands) + r")\s*\{", source)
        if match is None:
            break
        first_open = match.end() - 1
        first_close = _matching_brace(source, first_open)
        if first_close is None:
            break
        second_open = first_close + 1
        while second_open < len(source) and source[second_open].isspace():
            second_open += 1
        first = _expand_math_constructs(source[first_open + 1 : first_close], depth + 1)
        if second_open < len(source) and source[second_open] == "{":
            second_close = _matching_brace(source, second_open)
            if second_close is None:
                break
            second = _expand_math_constructs(
                source[second_open + 1 : second_close], depth + 1
            )
            second_end = second_close + 1
        else:
            token_match = re.match(
                r"\\[A-Za-z]+|[A-Za-z0-9]+", source[second_open:]
            )
            if token_match is None:
                break
            second = _expand_math_constructs(
                token_match.group(0), depth + 1
            )
            second_end = second_open + len(token_match.group(0))
        if match.group(1) == "binom":
            replacement = f"C({first},{second})"
        else:
            replacement = f"({first})/({second})"
        source = source[: match.start()] + replacement + source[second_end:]

    single_commands = (
        "text",
        "mathrm",
        "mathbf",
        "mathit",
        "mathcal",
        "mathfrak",
        "operatorname",
        "boxed",
        "overline",
        "underline",
        "widehat",
        "hat",
        "vec",
        "sqrt",
        "mathbb",
        "pmod",
    )
    while True:
        match = re.search(r"\\(" + "|".join(single_commands) + r")\s*\{", source)
        if match is None:
            break
        opening = match.end() - 1
        closing = _matching_brace(source, opening)
        if closing is None:
            break
        argument = _expand_math_constructs(source[opening + 1 : closing], depth + 1)
        command = match.group(1)
        if command == "sqrt":
            replacement = f"√({argument})"
        elif command == "mathbb":
            symbols = {"R": "ℝ", "Z": "ℤ", "N": "ℕ", "Q": "ℚ", "C": "ℂ"}
            replacement = symbols.get(argument, argument)
        elif command == "pmod":
            replacement = f" mod {argument}"
        elif command == "vec":
            replacement = f"→{argument}"
        else:
            replacement = argument
        source = source[: match.start()] + replacement + source[closing + 1 :]
    return source


def _render_math_fragment(source: str) -> str:
    """Render one LaTeX fragment without adding an outer semantic wrapper."""
    # A LaTeX row separator ("\\" or "\\[2pt]") inside a math span becomes a
    # line break instead of a stray backslash in the visible text.
    source = re.sub(r"\\\\(?:\s*\[[^\]]*\])?", "<br>", source)
    # Escaped braces are *literal* braces (set literals such as \{1, 2\}).
    # Park them behind placeholders so the final brace cleanup below keeps
    # them instead of deleting them.
    source = source.replace("\\{", "\x01").replace("\\}", "\x02")
    source = _expand_math_constructs(source)
    for pattern, replacement in _MATH_REPLACEMENTS:
        source = re.sub(pattern, replacement, source)
    source = re.sub(
        r"\\(?:displaystyle|textstyle|scriptstyle|limits|bigl|bigr|Bigl|Bigr|big|Big|bigg|Bigg)\b",
        "",
        source,
    )
    source = re.sub(r"\\([A-Za-z]+)", r"\1", source)
    source = html.escape(source, quote=False)
    source = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", source)
    source = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", source)
    source = re.sub(r"\^([A-Za-z0-9+-])", r"<sup>\1</sup>", source)
    source = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", source)
    source = source.replace("{", "").replace("}", "")
    source = source.replace("\x01", "{").replace("\x02", "}")
    return source


def _strip_math_delimiters(source: str) -> str:
    """Strip math delimiters from table-cell text.

    Tableau/array cell text is already pre-rendered to Unicode by the caller
    (``_render_tableau_array`` removes the ``$`` wrappers), so any ``$`` that
    remains is a stray delimiter wrapper that would leak into visible HTML.
    ``_render_math_fragment`` does not strip ``$`` itself, so we remove them here
    before rendering.  This removes every ``$`` (whole-cell wrappers, embedded
    ones such as ``left:$∨$``, and partial ones such as `` $∃``).
    """
    return source.replace("$", "")


def _math_environment_rows(body: str) -> list[list[str]]:
    """Split the small array/aligned/cases subset into rows and cells."""
    rows: list[list[str]] = []
    row_groups = re.split(r"\\\\(?:\s*\[[^\]]*\])?", body)
    for row_group in row_groups:
        for raw_row in re.split(r"\n+", row_group):
            raw_row = re.sub(r"\\hline(?:\s+|$)", "", raw_row).strip()
            if not raw_row:
                continue
            rows.append([cell.strip() for cell in raw_row.split("&")])
    return rows


def _render_latex_array_table(rows: Sequence[Sequence[str]]) -> str:
    """Render an array environment as a real, scrollable table."""
    if not rows:
        return ""

    def render_cell(cell: str) -> str:
        if not cell:
            return ""
        if re.fullmatch(r"[0-9.,\s+\-]+", cell):
            return html.escape(cell)
        return _render_math_fragment(_strip_math_delimiters(cell))

    header = "".join(f"<th>{render_cell(cell)}</th>" for cell in rows[0])
    body_rows = []
    for row in rows[1:]:
        cells = "".join(f"<td>{render_cell(cell)}</td>" for cell in row)
        body_rows.append(f"<tr>{cells}</tr>")
    return (
        '<div class="table-wrap"><table class="latex-array">'
        f"<thead><tr>{header}</tr></thead>"
        f"<tbody>{''.join(body_rows)}</tbody>"
        "</table></div>"
    )


def _render_math_environment(environment: str, body: str, spec: str = "") -> str:
    """Render common display-math environments as compact, readable spans."""
    rows = _math_environment_rows(body)
    if not rows:
        return _render_math_fragment(body)

    if environment == "array":
        column_count = len(re.findall(r"[clr]", spec))
        if not column_count:
            column_count = max(len(row) for row in rows)
        rendered_rows = []
        for row in rows:
            cells = "".join(
                f'<span class="math-array-cell">{_render_math_fragment(_strip_math_delimiters(cell))}</span>'
                for cell in row
            )
            rendered_rows.append(
                f'<span class="math-array-row">{cells}</span>'
            )
        return (
            f'<span class="math-array" style="--math-columns: {column_count}">'
            f"{''.join(rendered_rows)}</span>"
        )

    if environment == "cases":
        rendered_rows = []
        for row in rows:
            cells = "".join(
                f'<span class="math-case-cell">{_render_math_fragment(cell)}</span>'
                for cell in row
            )
            rendered_rows.append(
                f'<span class="math-case-row">{cells}</span>'
            )
        return f'<span class="math-cases">{"".join(rendered_rows)}</span>'

    rendered_rows = []
    for row in rows:
        cells = "".join(
            f'<span class="math-aligned-cell">{_render_math_fragment(cell)}</span>'
            for cell in row
        )
        rendered_rows.append(
            f'<span class="math-aligned-row">{cells}</span>'
        )
    return f'<span class="math-aligned">{"".join(rendered_rows)}</span>'


def _render_math(latex: str, display: bool = False) -> str:
    source = latex.strip()
    if source.startswith("$$") and source.endswith("$$"):
        source = source[2:-2].strip()
    elif source.startswith("$") and source.endswith("$"):
        source = source[1:-1].strip()
    elif source.startswith(r"\(") and source.endswith(r"\)"):
        source = source[2:-2].strip()
    elif source.startswith(r"\[") and source.endswith(r"\]"):
        source = source[2:-2].strip()

    environment_match = re.search(
        r"(?P<prefix>.*?)\\begin\{(?P<environment>array|aligned|cases)\}"
        r"(?:\{(?P<spec>[^{}]*)\})?"
        r"(?P<body>.*?)\\end\{(?P=environment)\}(?P<suffix>.*)",
        source,
        re.DOTALL,
    )
    if environment_match is None:
        rendered = _render_math_fragment(source)
        wrapper_element = "span"
    else:
        prefix = _render_math_fragment(environment_match.group("prefix"))
        suffix = _render_math_fragment(environment_match.group("suffix"))
        environment_name = environment_match.group("environment")
        environment_body = environment_match.group("body")
        environment_spec = environment_match.group("spec") or ""
        if (
            display
            and environment_name == "array"
            and not prefix.strip()
            and not suffix.strip()
        ):
            rendered = _render_latex_array_table(
                _math_environment_rows(environment_body)
            )
            wrapper_element = "div"
        else:
            environment = _render_math_environment(
                environment_name,
                environment_body,
                environment_spec,
            )
            rendered = prefix + environment + suffix
            wrapper_element = "span"

    if environment_match is None:
        label_text = latex.strip()
    else:
        environment_name = environment_match.group("environment")
        label_text = {
            "array": "Mathematical array table",
            "cases": "Piecewise mathematical expression",
            "aligned": "Aligned mathematical expression",
        }[environment_name]
    label = html.escape(label_text, quote=True)
    css_class = "math math-display" if display else "math math-inline"
    return (
        f'<{wrapper_element} class="{css_class}" role="math" aria-label="{label}">'
        f"{rendered}</{wrapper_element}>"
    )


def _clean_prose_latex(text: str) -> str:
    """Remove LaTeX escaping that sits *outside* a math span.

    Exam PDFs are full of escaped punctuation (``\\{``, ``\\%``, ``\\#``) and
    row markers (``\\\\``) that end up in plain prose. Left alone they show up
    as stray backslashes in the rendered page.
    """
    # Escaped punctuation: \{ \} \# \% \+
    text = re.sub(r"\\([{}#%+])", r"\1", text)
    # An escaped ampersand must stay a literal ampersand in the HTML.
    text = text.replace("\\&", "&")
    # LaTeX spacing commands in prose.
    text = re.sub(r"\\(?:,|;|:|!| )", " ", text)
    # A couple of word commands that regularly appear between math spans.
    text = re.sub(r"\\iff\b", "⇔", text)
    text = re.sub(r"\\implies\b", "⟹", text)
    # A double backslash in prose is a row/line marker: render it as a break.
    text = re.sub(r"\\\\", "<br>", text)
    return text


def render_inline(markdown_text: str) -> str:
    """Render the safe inline subset used by statements and markdown."""
    tokens: list[str] = []

    def add_token(rendered: str) -> str:
        token = f"\ue000{len(tokens)}\ue001"
        tokens.append(rendered)
        return token

    def protect(match: re.Match[str]) -> str:
        if match.group("code") is not None:
            code = match.group("code")
            if len(code) > 2 and code.startswith(" ") and code.endswith(" "):
                code = code[1:-1]
            rendered = f"<code>{html.escape(code)}</code>"
        else:
            math = match.group("math")
            display = math.startswith(("$$", r"\[", r"\begin{array}"))
            rendered = _render_math(math, display=display)
        return add_token(rendered)

    protected = _INLINE_TOKEN_RE.sub(protect, markdown_text)
    # Some extracted exam questions contain LaTeX without the schema's `$`
    # delimiters. Convert only command-bearing lines, leaving prose and code
    # untouched. Literal PDF line-break markers are normalized first.
    protected = re.sub(
        r"\\n(?=(?:[A-ZÆØÅ][A-Za-zÆØÅæøå]+|[a-z]\b))",
        "\n",
        protected,
    )
    # PDF extraction occasionally leaves a page-break marker as a leading "n"
    # before the next Danish sentence (for example, "nHvilken").
    protected = re.sub(r"(?m)^n(?=[A-ZÆØÅ])", "", protected)
    normalized_lines: list[str] = []
    for line in protected.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        ending = line[len(body) :]
        # Lines that already contain a protected code span or $...$ math are
        # left untouched: their delimiters were consumed by the token regex.
        if _TOKEN_RE.search(body):
            normalized_lines.append(body + ending)
            continue
        if _RAW_LATEX_COMMAND_RE.search(body) and _is_mostly_math(body):
            body = add_token(_render_math(body))
        normalized_lines.append(body + ending)
    protected = "".join(normalized_lines)
    # Link destinations are parsed after escaping. Escape quotes as well as
    # angle brackets so a Markdown URL cannot inject HTML attributes.
    rendered = html.escape(protected, quote=True)
    # LaTeX escaping that sits in prose (outside a math span) is cleaned up
    # after escaping, so the replacements above must stay HTML-safe.
    rendered = _clean_prose_latex(rendered)

    def link_replacement(match: re.Match[str]) -> str:
        label, url = match.group(1), match.group(2)
        lowered = url.lower().strip()
        if lowered.startswith(("javascript:", "data:", "vbscript:")):
            return label
        external = lowered.startswith(("http://", "https://", "mailto:"))
        attrs = ' target="_blank" rel="noopener noreferrer"' if external else ""
        return f'<a href="{url}"{attrs}>{label}</a>'

    rendered = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        link_replacement,
        rendered,
    )
    rendered = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", rendered)
    rendered = re.sub(r"__(.+?)__", r"<strong>\1</strong>", rendered)
    rendered = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", rendered)
    rendered = re.sub(r"(?<!\w)_([^_\n]+)_(?!\w)", r"<em>\1</em>", rendered)
    rendered = re.sub(r"~~(.+?)~~", r"<del>\1</del>", rendered)

    for index, token in enumerate(tokens):
        rendered = rendered.replace(f"\ue000{index}\ue001", token)
    return rendered


def _slugify_heading(value: str, strip_leading_digits: bool = False) -> str:
    plain = re.sub(r"[`*_$]", "", value)
    plain = re.sub(r"\\[A-Za-z]+", "", plain)
    if strip_leading_digits:
        # Strip leading digits/punctuation so numbered headings like
        # ``## 1. Implication rewrite`` yield a clean ``implication-rewrite``
        # slug instead of ``1-implication-rewrite``.
        plain = re.sub(r"^[0-9]+[ .:\)\-]*\s*", "", plain)
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", plain).strip("-").lower()
    return slug or "section"


def _split_table_row(line: str) -> list[str]:
    """Split a markdown table row into cells.

    A ``|`` that appears inside inline or display LaTeX (for example
    ``$|A|$`` or ``$2^{|A|^2}$``) is part of the formula, not a cell
    separator, so the row is scanned with the math regions masked out
    before it is split.
    """
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    current: list[str] = []
    index = 0
    length = len(stripped)
    while index < length:
        char = stripped[index]
        if char == "\\" and index + 1 < length:
            current.append(stripped[index : index + 2])
            index += 2
            continue
        # Detect the start of a math region and copy it verbatim.
        opener = None
        closer = None
        if stripped[index : index + 2] == "$$":
            opener, closer = "$$", "$$"
        elif char == "$":
            opener, closer = "$", "$"
        elif stripped[index : index + 2] == "\\(":
            opener, closer = "\\(", "\\)"
        elif stripped[index : index + 2] == "\\[":
            opener, closer = "\\[", "\\]"
        if opener is not None:
            found = stripped.find(closer, index + len(opener))
            if found == -1:
                # No closing delimiter: treat the rest of the row as plain text.
                current.append(stripped[index:])
                index = length
                continue
            current.append(stripped[index : found + len(closer)])
            index = found + len(closer)
            continue
        if char == "|":
            cells.append("".join(current))
            current = []
            index += 1
            continue
        current.append(char)
        index += 1
    cells.append("".join(current))
    return [cell.strip() for cell in cells]


def _is_table_separator(line: str) -> bool:
    cells = _split_table_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells)


def _is_block_start(line: str) -> bool:
    stripped = line.strip()
    return bool(
        not stripped
        or re.match(r"^#{1,6}\s+", stripped)
        or stripped.startswith(("```", "~~~", ">"))
        or re.match(r"^[-*+]\s+", stripped)
        or re.match(r"^\d+[.)]\s+", stripped)
        or re.match(r"^([-*_])(?:\s*\1){2,}$", stripped)
        or stripped.startswith("$$")
    )


class MarkdownRenderer:
    def __init__(self) -> None:
        self.heading_counts: dict[str, int] = {}

    def heading_id(self, title: str, strip_leading_digits: bool = False) -> str:
        base = _slugify_heading(title, strip_leading_digits=strip_leading_digits)
        count = self.heading_counts.get(base, 0) + 1
        self.heading_counts[base] = count
        return base if count == 1 else f"{base}-{count}"

    def render(self, markdown_text: str, strip_leading_digits: bool = False) -> str:
        lines = markdown_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        output: list[str] = []
        index = 0
        while index < len(lines):
            line = lines[index]
            stripped = line.strip()
            if not stripped:
                index += 1
                continue

            fence_match = re.match(r"^(```|~~~)\s*([^\s`]*)", stripped)
            if fence_match:
                fence = fence_match.group(1)
                language = fence_match.group(2)
                index += 1
                code_lines: list[str] = []
                while index < len(lines) and not lines[index].strip().startswith(fence):
                    code_lines.append(lines[index])
                    index += 1
                if index < len(lines):
                    index += 1
                language_attr = f' class="language-{html.escape(language, quote=True)}"' if language else ""
                output.append(
                    f"<pre{language_attr}><code>{html.escape(chr(10).join(code_lines))}</code></pre>"
                )
                continue

            heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", stripped)
            if heading_match:
                level = len(heading_match.group(1))
                title = heading_match.group(2)
                heading_id = self.heading_id(title, strip_leading_digits=strip_leading_digits)
                output.append(
                    f'<h{level} id="{html.escape(heading_id, quote=True)}">'
                    f"{render_inline(title)}</h{level}>"
                )
                index += 1
                continue

            if re.match(r"^([-*_])(?:\s*\1){2,}$", stripped):
                output.append("<hr>")
                index += 1
                continue

            if (
                index + 1 < len(lines)
                and "|" in line
                and _is_table_separator(lines[index + 1])
            ):
                headers = _split_table_row(line)
                index += 2
                rows: list[list[str]] = []
                while index < len(lines) and lines[index].strip() and "|" in lines[index]:
                    rows.append(_split_table_row(lines[index]))
                    index += 1
                output.append("<div class=\"table-wrap\"><table><thead><tr>")
                output.extend(f"<th>{render_inline(cell)}</th>" for cell in headers)
                output.append("</tr></thead><tbody>")
                for row in rows:
                    output.append("<tr>")
                    for cell in row:
                        output.append(f"<td>{render_inline(cell)}</td>")
                    output.append("</tr>")
                output.append("</tbody></table></div>")
                continue

            if stripped.startswith(">"):
                quote_lines: list[str] = []
                while index < len(lines) and lines[index].strip().startswith(">"):
                    quote_lines.append(re.sub(r"^\s*>\s?", "", lines[index]))
                    index += 1
                output.append(f"<blockquote>{self.render(chr(10).join(quote_lines))}</blockquote>")
                continue

            if stripped.startswith("$$"):
                if len(stripped) > 4 and stripped.endswith("$$"):
                    math_text = stripped
                    index += 1
                else:
                    # The opening "$$" line still carries content: keep it.
                    math_lines: list[str] = [stripped[2:].strip()]
                    index += 1
                    while index < len(lines):
                        math_line = lines[index].strip()
                        index += 1
                        if math_line.endswith("$$"):
                            math_lines.append(math_line[:-2].strip())
                            break
                        math_lines.append(math_line)
                    math_text = " ".join(part for part in math_lines if part)
                output.append(_render_math(math_text, display=True))
                continue

            list_match = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
            if list_match:
                list_html, index = self._render_list(lines, index, len(list_match.group(1)))
                output.append(list_html)
                continue

            paragraph_lines = [stripped]
            index += 1
            while index < len(lines) and not _is_block_start(lines[index]):
                paragraph_lines.append(lines[index].strip())
                index += 1
            output.append(f"<p>{render_inline(' '.join(paragraph_lines))}</p>")
        return "\n".join(output)

    def _render_list(
        self, lines: Sequence[str], start: int, base_indent: int
    ) -> tuple[str, int]:
        first_match = re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[start])
        if not first_match:
            return "", start + 1
        ordered = first_match.group(1)[0].isdigit()
        tag = "ol" if ordered else "ul"
        items: list[str] = []
        index = start
        while index < len(lines):
            match = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", lines[index])
            if not match:
                if not lines[index].strip():
                    next_match = None
                    for lookahead in range(index + 1, len(lines)):
                        if lines[lookahead].strip():
                            next_match = re.match(
                                r"^(\s*)([-*+]|\d+[.)])\s+", lines[lookahead]
                            )
                            break
                    if next_match and len(next_match.group(1)) >= base_indent:
                        index += 1
                        continue
                break
            indent = len(match.group(1))
            if indent < base_indent:
                break
            if indent > base_indent:
                break
            item_lines = [match.group(3)]
            index += 1
            while index < len(lines):
                next_match = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", lines[index])
                if next_match:
                    next_indent = len(next_match.group(1))
                    if next_indent <= base_indent:
                        break
                    nested_html, index = self._render_list(lines, index, next_indent)
                    item_lines.append(nested_html)
                    continue
                if not lines[index].strip():
                    break
                if len(lines[index]) - len(lines[index].lstrip()) > base_indent:
                    item_lines.append(lines[index].strip())
                    index += 1
                    continue
                break
            rendered_parts: list[str] = []
            text_buffer: list[str] = []

            def flush_text() -> None:
                if text_buffer:
                    rendered_parts.append(render_inline(" ".join(text_buffer)))
                    text_buffer.clear()

            for part in item_lines:
                if part.startswith("<ul>") or part.startswith("<ol>"):
                    flush_text()
                    rendered_parts.append(part)
                else:
                    text_buffer.append(part)
            flush_text()
            body = "".join(rendered_parts)
            items.append(f"<li>{body}</li>")
        return f"<{tag}>{''.join(items)}</{tag}>", index


def render_markdown(markdown_text: str, strip_leading_digits: bool = False) -> str:
    """Render the supported markdown subset to safe, semantic HTML."""
    return MarkdownRenderer().render(markdown_text, strip_leading_digits=strip_leading_digits)


def plain_text(markdown_text: str) -> str:
    """Create a compact human-readable representation for search snippets."""
    text = re.sub(r"```.*?```", " ", markdown_text, flags=re.DOTALL)
    text = re.sub(r"\$\$(.*?)\$\$", r" \1 ", text, flags=re.DOTALL)
    text = re.sub(r"\$([^$]*)\$", r" \1 ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    # Strip leftover LaTeX command markers so snippets/nav links stay readable.
    text = re.sub(r"\\(?:[A-Za-z]+|.)", " ", text)
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"[*_`>#|]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def build_search_records(
    exams: Sequence[Exam],
    topics: Sequence[Topic],
    guides: Sequence[Guide] = (),
    simulations: Sequence[Simulation] = (),
    cheatsheets: Sequence[Cheatsheet] = (),
    derivations: Sequence[Derivation] = (),
    formula_explorers: Sequence[FormulaExplorer] = (),
    workthroughs: Sequence[Workthrough] = (),
) -> list[dict[str, object]]:
    """Build the flat, deterministic search index shared by JSON and JavaScript."""
    records: list[dict[str, object]] = []
    topic_titles = {topic.slug: topic.title for topic in topics}
    for exam in sorted(exams, key=lambda item: item.exam_id):
        for question in sorted(exam.questions, key=lambda item: (item.number, item.id)):
            topic_names = [
                topic_titles.get(slug, slug.replace("-", " ")) for slug in question.topic
            ]
            aliases = sorted(
                {
                    alias
                    for slug in question.topic
                    for alias in TOPIC_SEARCH_ALIASES.get(slug, ())
                }
            )
            fields = {
                "statement": plain_text(question.statement),
                "options": [plain_text(option) for option in question.options],
                "answer": plain_text(question.correct_answer or ""),
                "solution": [plain_text(step) for step in question.solution],
                "tags": sorted(set(question.tags)),
                "topics": sorted(set([*question.topic, *topic_names])),
                "difficulty": question.difficulty,
                "aliases": aliases,
            }
            searchable_parts = [
                fields["statement"],
                *fields["options"],
                fields["answer"],
                *fields["solution"],
                *fields["tags"],
                *fields["topics"],
                *aliases,
            ]
            search_text = "\n".join(part for part in searchable_parts if part)
            records.append(
                {
                    "type": "question",
                    "id": question.id,
                    "exam_id": exam.exam_id,
                    "exam_title": exam.title,
                    "number": question.number,
                    "title": f"{exam.exam_id.upper()} · Question {question.number}",
                    "snippet": fields["statement"][:260],
                    "text": search_text,
                    "search_text": search_text,
                    "aliases": aliases,
                    "fields": fields,
                    "tags": fields["tags"],
                    "url": f"pages/exam-{exam.exam_id}.html#{quote(question.id, safe='-_.')}",
                }
            )
    for topic in sorted(topics, key=lambda item: item.slug):
        topic_search_text = plain_text(topic.markdown)
        aliases = list(TOPIC_SEARCH_ALIASES.get(topic.slug, ()))
        fields = {
            "title": topic.title,
            "content": topic_search_text,
            "topics": [topic.title],
            "aliases": aliases,
        }
        search_text = "\n".join(
            part for part in (topic.title, topic_search_text, *aliases) if part
        )
        records.append(
            {
                "type": "topic",
                "id": topic.slug,
                "title": topic.title,
                "snippet": topic_search_text[:260],
                "text": search_text,
                "search_text": search_text,
                "aliases": aliases,
                "fields": fields,
                "tags": [topic.slug],
                "url": f"pages/topic-{topic.slug}.html",
            }
        )
    for guide in sorted(guides, key=lambda item: item.slug):
        guide_text = plain_text(guide.markdown)
        topic_names = [
            topic_titles.get(slug, slug.replace("-", " ")) for slug in guide.topics
        ]
        aliases = sorted(
            {
                alias
                for slug in guide.topics
                for alias in TOPIC_SEARCH_ALIASES.get(slug, ())
            }
        )
        fields = {
            "title": guide.title,
            "content": guide_text,
            "topics": topic_names,
            "summary": _guide_summary(guide),
            "aliases": aliases,
        }
        search_text = "\n".join(
            part for part in (guide.title, guide_text, *topic_names, *aliases) if part
        )
        records.append(
            {
                "type": "guide",
                "id": guide.slug,
                "title": guide.title,
                "snippet": fields["summary"],
                "text": search_text,
                "search_text": search_text,
                "aliases": aliases,
                "fields": fields,
                "tags": sorted(guide.topics),
                "url": f"pages/guide-{guide.slug}.html",
            }
        )
    for simulation in sorted(simulations, key=lambda item: item.slug):
        fields = {
            "title": simulation.title,
            "description": simulation.description,
        }
        search_text = "\n".join(
            part for part in (simulation.title, simulation.description) if part
        )
        records.append(
            {
                "type": "simulation",
                "id": simulation.slug,
                "title": simulation.title,
                "snippet": simulation.description,
                "text": search_text,
                "search_text": search_text,
                "aliases": [],
                "fields": fields,
                "tags": ["simulation"],
                "url": f"simulations/{simulation.slug}.html",
            }
        )
    for cheatsheet in sorted(cheatsheets, key=lambda item: item.slug):
        cheatsheet_text = plain_text(cheatsheet.markdown)
        fields = {
            "title": cheatsheet.title,
            "content": cheatsheet_text,
            "topics": [cheatsheet.slug],
        }
        search_text = "\n".join(
            part for part in (cheatsheet.title, cheatsheet_text) if part
        )
        records.append(
            {
                "type": "cheatsheet",
                "id": cheatsheet.slug,
                "title": cheatsheet.title,
                "snippet": cheatsheet_text[:260],
                "text": search_text,
                "search_text": search_text,
                "aliases": [],
                "fields": fields,
                "tags": [cheatsheet.slug],
                "url": f"pages/cheatsheet-{cheatsheet.slug}.html",
            }
        )
    for workthrough in sorted(workthroughs, key=lambda item: item.slug):
        workthrough_text = plain_text(workthrough.markdown)
        fields = {
            "title": workthrough.title,
            "content": workthrough_text,
            "question_id": workthrough.question_id,
        }
        search_text = "\n".join(
            part for part in (workthrough.title, workthrough_text) if part
        )
        records.append(
            {
                "type": "workthrough",
                "id": workthrough.slug,
                "title": workthrough.title,
                "snippet": workthrough_text[:260],
                "text": search_text,
                "search_text": search_text,
                "aliases": [],
                "fields": fields,
                "tags": ["workthrough"],
                "url": f"pages/workthrough-{workthrough.slug}.html",
            }
        )
    for derivation in sorted(derivations, key=lambda item: item.slug):
        derivation_text = plain_text(derivation.markdown)
        fields = {
            "title": derivation.title,
            "content": derivation_text,
        }
        search_text = "\n".join(
            part for part in (derivation.title, derivation_text) if part
        )
        records.append(
            {
                "type": "derivation",
                "id": derivation.slug,
                "title": derivation.title,
                "snippet": derivation_text[:260],
                "text": search_text,
                "search_text": search_text,
                "aliases": [],
                "fields": fields,
                "tags": ["derivation"],
                "url": f"pages/derivation-{derivation.slug}.html",
            }
        )
    for explorer in sorted(formula_explorers, key=lambda item: item.slug):
        explorer_text = plain_text(explorer.markdown)
        fields = {
            "title": explorer.title,
            "content": explorer_text,
        }
        search_text = "\n".join(
            part for part in (explorer.title, explorer_text) if part
        )
        records.append(
            {
                "type": "formula-explorer",
                "id": explorer.slug,
                "title": explorer.title,
                "snippet": explorer_text[:260],
                "text": search_text,
                "search_text": search_text,
                "aliases": [],
                "fields": fields,
                "tags": ["formula-explorer"],
                "url": f"pages/formula-explorer-{explorer.slug}.html",
            }
        )
    return records


def source_function_details(source_path: Path) -> dict[str, dict[str, str]]:
    """Extract public signatures and docstrings without importing third-party modules."""
    details: dict[str, dict[str, str]] = {}
    try:
        tree = ast.parse(source_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, SyntaxError) as exc:
        print(f"Warning: could not inspect {source_path}: {exc}", file=sys.stderr)
        return details

    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if node.name.startswith("_"):
            continue
        arguments = ast.unparse(node.args)
        signature = f"{node.name}({arguments})"
        if node.returns is not None:
            signature += f" -> {ast.unparse(node.returns)}"
        docstring = ast.get_docstring(node) or ""
        first_paragraph = " ".join(
            paragraph.strip() for paragraph in docstring.split("\n\n") if paragraph.strip()
        )
        details[node.name] = {
            "signature": signature,
            "docstring": first_paragraph or "No docstring is provided in the source.",
        }
    return details


CALCULATOR_GUIDES: tuple[dict[str, object], ...] = (
    {
        "category": "Number theory and congruences",
        "functions": (
            {
                "name": "extended_euclidean_table",
                "purpose": "Run the integer extended Euclidean algorithm and return each quotient, remainder, and Bézout coefficient as a table.",
                "exam_use": "Use it to find gcd(a, b) and integers s,t with gcd(a,b)=sa+tb; the last non-zero remainder is the gcd.",
                "example": "extended_euclidean_table(240, 46)",
            },
            {
                "name": "congruences_system_solver",
                "purpose": "Solve a simultaneous congruence system with the Chinese remainder theorem.",
                "exam_use": "For pairwise-coprime moduli, use [[a1,n1], ...]; it returns (x, m), with all solutions x+mk.",
                "example": 'congruences_system_solver([[1, 2], [3, 5]])',
            },
            {
                "name": "totient_prime_product",
                "purpose": "Compute Euler's totient for a product of two distinct primes.",
                "exam_use": "For primes p<q, φ(pq)=(p−1)(q−1). The helper checks primality and ordering.",
                "example": "totient_prime_product(11, 13)",
            },
            {
                "name": "solve_linear_congruence",
                "purpose": "Solve one linear congruence ax ≡ b (mod m) over the integers.",
                "exam_use": "A solution exists only when gcd(a,m) divides b. The result (residue, period) means x ≡ residue (mod period); no solution returns None.",
                "example": "solve_linear_congruence(6, 3, 27)",
            },
        ),
    },
    {
        "category": "Polynomials",
        "functions": (
            {
                "name": "polynomial_gcd",
                "purpose": "Return the monic greatest common divisor of two polynomials.",
                "exam_use": "Use it after checking the problem's coefficient convention; the returned gcd is made monic.",
                "example": 'polynomial_gcd("x**2 - 1", "x**2 + 2*x + 1")',
            },
            {
                "name": "polynomial_extended_gcd",
                "purpose": "Return the monic polynomial gcd together with Bézout coefficients s and t.",
                "exam_use": "The result satisfies gcd = s·poly1 + t·poly2; this is the polynomial analogue of the extended Euclidean algorithm.",
                "example": 'polynomial_extended_gcd("x**2 - 1", "x**2 + 2*x + 1")',
            },
            {
                "name": "polynomial_extended_euclidean_table",
                "purpose": "Display the polynomial extended Euclidean algorithm as a readable table.",
                "exam_use": "Use it to inspect every division step and verify the final Bézout identity.",
                "example": 'polynomial_extended_euclidean_table("x**2 - 1", "x**2 + 2*x + 1")',
            },
            {
                "name": "coefficient_of_monomial",
                "purpose": "Extract the coefficient of one monomial from a SymPy-compatible expression.",
                "exam_use": "Pass the expanded polynomial expression and a dictionary of requested powers, for example {\"x\": 2, \"y\": 1}.",
                "example": 'coefficient_of_monomial("(x + y)**3", {"x": 2, "y": 1})',
            },
        ),
    },
    {
        "category": "Counting",
        "functions": (
            {
                "name": "subset_count_size",
                "purpose": "Return the number of k-element subsets of an n-element set.",
                "exam_use": "This is the binomial coefficient C(n,k); use it when order does not matter and repetition is forbidden.",
                "example": "subset_count_size(10, 3)",
            },
            {
                "name": "get_permutations",
                "purpose": "List every permutation of the supplied characters or items.",
                "exam_use": "Use for small cases where listing makes the distinction between orderings and subsets visible.",
                "example": 'get_permutations("ABC")',
            },
            {
                "name": "get_r_permutations",
                "purpose": "List every ordered selection of r distinct items.",
                "exam_use": "Use when order matters, repetition is forbidden, and not all items are selected.",
                "example": 'get_r_permutations("ABCD", 2)',
            },
            {
                "name": "get_combinations",
                "purpose": "List every non-empty subset of the supplied items.",
                "exam_use": "Use to expose a small counting model before replacing enumeration with a formula.",
                "example": 'get_combinations("ABCD")',
            },
            {
                "name": "get_r_combinations",
                "purpose": "List every unordered selection of r distinct items.",
                "exam_use": "Use when order does not matter and repetition is forbidden.",
                "example": 'get_r_combinations("ABCD", 2)',
            },
            {
                "name": "derangements_count",
                "purpose": "Compute the number D(n) of derangements of n objects.",
                "exam_use": "A derangement has no fixed points; use the exact alternating-sum formula implemented here.",
                "example": "derangements_count(5)",
            },
            {
                "name": "get_derangements",
                "purpose": "List all permutations in which no object remains in its original position.",
                "exam_use": "Use on a small example to check inclusion–exclusion or a recurrence for D(n).",
                "example": 'get_derangements("ABCD")',
            },
            {
                "name": "subset_parity_counts_1_to_n",
                "purpose": "Return counts for three parity cases over subsets of {1,...,n}.",
                "exam_use": "Use this as an inclusion–exclusion/parity helper when the answer options separate odd/even subset sums or sizes.",
                "example": "subset_parity_counts_1_to_n(5)",
            },
            {
                "name": "count_permutations_with_constraints",
                "purpose": "Count permutations subject to optional must-contain, must-not-contain, and exactly-one constraints.",
                "exam_use": "Use on a small alphabet to validate a constrained-counting argument; the returned integer is the count.",
                "example": 'count_permutations_with_constraints("ABC", must_contain_any=["A"])',
            },
            {
                "name": "inclusion_exclusion_count",
                "purpose": "Compute the size of the union of a finite sequence of finite sets by inclusion–exclusion.",
                "exam_use": "Pass the sets in any order. The helper adds singleton intersections, subtracts pairwise intersections, adds triple intersections, and so on.",
                "example": "inclusion_exclusion_count([{1, 2, 3}, {3, 4}, {4, 5}])",
            },
        ),
    },
    {
        "category": "Relations, functions, sets, and logic",
        "functions": (
            {
                "name": "classify_relation",
                "purpose": "Test a relation for the standard reflexive, symmetric, antisymmetric, and transitive properties and classify it.",
                "exam_use": "Represent R as a set of ordered pairs and S as the underlying set; inspect every returned property before the label.",
                "example": 'classify_relation({1, 2}, {(1, 1), (2, 2)})',
            },
            {
                "name": "classify_function_finite",
                "purpose": "Check a finite function for well-definedness, injectivity, and surjectivity.",
                "exam_use": "Pass the domain, codomain, and a callable; the result includes the mapping and a counterexample when not well defined.",
                "example": "classify_function_finite([1, 2], [1, 2], lambda x: x)",
            },
            {
                "name": "classify_linear_function_descriptor",
                "purpose": "Parse and classify a linear function descriptor such as “f: NN -> NN, f(x)=2x+7”.",
                "exam_use": "Use it for linear maps over N, Z, Q, or R; only expressions of degree at most one are supported.",
                "example": 'classify_linear_function_descriptor("f: NN -> NN, f(x)=2x+7")',
            },
            {
                "name": "evaluate_set_expression",
                "purpose": "Evaluate union, intersection, difference, and complement expressions over finite sets.",
                "exam_use": "Supply a dictionary of named sets and the universal set; ~ is complement, union/inter/without are also accepted.",
                "example": 'evaluate_set_expression("A union ~B", {"A": {1, 2}, "B": {2}}, {1, 2, 3})',
            },
            {
                "name": "find_equivalent_set_options",
                "purpose": "Find all option expressions equivalent to a target set expression.",
                "exam_use": "Enter each option exactly once; evaluate them against the same named sets and universal set.",
                "example": 'find_equivalent_set_options("A", ["A", "B"], {"A": {1}, "B": {2}}, {1, 2})',
            },
            {
                "name": "tautology_checker",
                "purpose": "Parse a propositional formula, enumerate all valuations, and report whether it is a tautology.",
                "exam_use": "Use <=>, =>/->, and/or/not (or ∧, ∨, ¬) and inspect the returned truth table as evidence.",
                "example": 'tautology_checker("p or not p")',
            },
        ),
    },
    {
        "category": "Graphs and pigeonhole helpers",
        "functions": (
            {
                "name": "hypercube_info",
                "purpose": "Return vertex count, edge count, degree, bipartiteness, and Hamiltonicity information for the n-cube.",
                "exam_use": "For Q_n, check 2^n vertices, n·2^(n−1) edges, and degree n before interpreting graph options.",
                "example": "hypercube_info(4)",
            },
            {
                "name": "minimum_selections_for_sum",
                "purpose": "Find the smallest worst-case number of draws that guarantees a pair with a specified sum.",
                "exam_use": "Apply the pigeonhole principle by finding all possible complementary pairs and counting the largest pair-free selection.",
                "example": "minimum_selections_for_sum([1, 2, 3, 4, 5], 7)",
            },
            {
                "name": "bipartite_degree_check",
                "purpose": "Classify whether degree sequences can form a simple or multi-edge bipartite graph.",
                "exam_use": "Use the Gale–Ryser conditions built into the simple-graph check and compare the returned sums.",
                "example": "bipartite_degree_check([2, 2], [1, 3])",
            },
        ),
    },
    {
        "category": "Set theory and cardinality",
        "functions": (
            {
                "name": "cantor_schroeder_bernstein_bijection",
                "purpose": "Construct a bijection A→B from injections f:A→B and g:B→A using the standard layer construction.",
                "exam_use": "Represent each injection as a dictionary. The helper validates the domains and injectivity, then returns the bijection h:A→B as a dictionary.",
                "example": "cantor_schroeder_bernstein_bijection({1, 2}, {3, 4}, {1: 3, 2: 4}, {3: 2, 4: 1})",
            },
        ),
    },
    {
        "category": "Binomial and combinatorics",
        "functions": (
            {
                "name": "binomial_simplify",
                "purpose": "Evaluate and explain a binomial coefficient C(n, k), including its factorial and product forms.",
                "exam_use": "Use it to confirm the value of C(n, k) and check the symmetry C(n, k) == C(n, n-k) before selecting an option.",
                "example": "binomial_simplify(10, 3)",
            },
            {
                "name": "binomial_expansion",
                "purpose": "Expand (x + y)^n into its binomial terms with coefficients and monomials.",
                "exam_use": "Use it to list every term of a binomial expansion and check which term contains a requested monomial.",
                "example": "binomial_expansion(4)",
            },
            {
                "name": "binomial_identity_check",
                "purpose": "Verify Vandermonde's convolution in both index conventions.",
                "exam_use": "Use it to confirm that a sum of products of binomial coefficients collapses to C(n+m, r).",
                "example": "binomial_identity_check(5, 3, 2)",
            },
            {
                "name": "multiset_coefficient",
                "purpose": "Compute the multiset coefficient C(n + k - 1, k) for stars-and-bars counting.",
                "exam_use": "Use it when choosing k items from n types with repetition allowed (order does not matter).",
                "example": "multiset_coefficient(5, 3)",
            },
            {
                "name": "hockey_stick",
                "purpose": "Check the hockey-stick identity sum_{i=r}^{n} C(i, r) = C(n+1, r+1).",
                "exam_use": "Use it to collapse a diagonal sum of binomial coefficients into a single coefficient.",
                "example": "hockey_stick(7, 3)",
            },
            {
                "name": "binom_row",
                "purpose": "Return the full row of binomial coefficients [C(n,0), C(n,1), ..., C(n,n)] for (1+x)^n.",
                "exam_use": "Use it to read off every binomial coefficient for a fixed n at a glance.",
                "example": "binom_row(6)",
            },
            {
                "name": "choose_arrange_breakdown",
                "purpose": "Decompose \"choose then arrange\": pick k from n objects, then order r of the chosen ones, total C(n, k) * P(k, r).",
                "exam_use": "Use it for committee-then-officers problems: choose the members, then arrange a chair and vice-chair.",
                "example": "choose_arrange_breakdown(10, 5, 2)",
            },
            {
                "name": "circular_permutation_count",
                "purpose": "Resolve the circular-seating conventions: rotations identical, with or without reflection symmetry, or labeled seats.",
                "exam_use": "Use it to pick the right circular count: (n-1)! when rotations match, (n-1)!/2 for necklaces, or n! for labeled seats.",
                "example": "circular_permutation_count(6)",
            },
            {
                "name": "surjection_count",
                "purpose": "Count onto functions from an n-element set to a k-element set via inclusion-exclusion or k! * S(n, k).",
                "exam_use": "Use it when every codomain element must be hit at least once; the two methods cross-check each other.",
                "example": "surjection_count(5, 3)",
            },
            {
                "name": "derangement_count",
                "purpose": "Count derangements D(n) via inclusion-exclusion and the recurrence D(n) = (n-1)(D(n-1)+D(n-2)).",
                "exam_use": "Use it for permutation-with-no-fixed-points problems; both methods agree on the value.",
                "example": "derangement_count(5)",
            },
            {
                "name": "binomial_example_table",
                "purpose": "Generate a sanity-check table of binomial rows, factorials, derangements, partitions, and related values for several n.",
                "exam_use": "Use it to spot-check multiple binomial and combinatorics values at once.",
                "example": "binomial_example_table()",
            },
            {
                "name": "binom_sanity_check",
                "purpose": "Cross-check a binomial coefficient against its factorial and product forms.",
                "exam_use": "Use it to verify a single C(n, k) value through two independent computations.",
                "example": "binom_sanity_check(10, 3)",
            },
            {
                "name": "binomial_coefficient_series",
                "purpose": "Return the series of binomial coefficients C(n, k) for k = 0..n as a dictionary.",
                "exam_use": "Use it to inspect the full coefficient profile for a fixed n.",
                "example": "binomial_coefficient_series(6)",
            },
        ),
    },
)


CALCULATOR_SNIPPETS: dict[str, str] = {
    "extended_euclidean_table": "extended_euclidean_table(a, b)",
    "congruences_system_solver": "congruences_system_solver([[a1, n1], [a2, n2]])",
    "polynomial_gcd": "polynomial_gcd(poly1, poly2)",
    "polynomial_extended_gcd": "polynomial_extended_gcd(poly1, poly2)",
    "polynomial_extended_euclidean_table": "polynomial_extended_euclidean_table(poly1, poly2)",
    "subset_count_size": "subset_count_size(n, k)",
    "get_permutations": 'get_permutations("ABC")',
    "get_r_permutations": 'get_r_permutations("ABC", r)',
    "get_combinations": 'get_combinations("ABC")',
    "get_r_combinations": 'get_r_combinations("ABC", r)',
    "derangements_count": "derangements_count(n)",
    "get_derangements": 'get_derangements("ABC")',
    "totient_prime_product": "totient_prime_product(p, q)",
    "classify_relation": "classify_relation(S, R)",
    "classify_function_finite": "classify_function_finite(domain, codomain, func)",
    "classify_linear_function_descriptor": 'classify_linear_function_descriptor("f: R -> R, f(x)=2x+1")',
    "evaluate_set_expression": 'evaluate_set_expression("A union B", sets, universal_set)',
    "tautology_checker": 'tautology_checker("p or not p")',
    "hypercube_info": "hypercube_info(n)",
    "minimum_selections_for_sum": "minimum_selections_for_sum(numbers, target_sum)",
    "subset_parity_counts_1_to_n": "subset_parity_counts_1_to_n(n)",
    "coefficient_of_monomial": 'coefficient_of_monomial(expression, {"x": 2})',
    "solve_linear_congruence": "solve_linear_congruence(a, b, m)",
    "inclusion_exclusion_count": "inclusion_exclusion_count(sets)",
    "cantor_schroeder_bernstein_bijection": (
        "cantor_schroeder_bernstein_bijection(a_set, b_set, f, g)"
    ),
    "binomial_simplify": "binomial_simplify(10, 3)",
    "binomial_expansion": "binomial_expansion(4)",
    "binomial_identity_check": "binomial_identity_check(5, 3, 2)",
    "multiset_coefficient": "multiset_coefficient(5, 3)",
    "hockey_stick": "hockey_stick(7, 3)",
    "binom_row": "binom_row(6)",
    "choose_arrange_breakdown": 'choose_arrange_breakdown(10, 5, 2)',
    "circular_permutation_count": "circular_permutation_count(6)",
    "surjection_count": "surjection_count(5, 3)",
    "derangement_count": "derangement_count(5)",
    "binomial_example_table": "binomial_example_table()",
    "binom_sanity_check": "binom_sanity_check(10, 3)",
    "binomial_coefficient_series": "binomial_coefficient_series(6)",
}


def calculator_snippet(function_name: str) -> str:
    call = CALCULATOR_SNIPPETS.get(function_name, f"{function_name}(...)")
    return f"from discrete_tools import {function_name}\n\n{call}"


NAV_ITEMS = (
    ("home", "Home", "index.html"),
    ("exams", "Exams", "exams.html"),
    ("topics", "Topics", "topics.html"),
    ("guides", "Guides", "guides.html"),
    ("simulations", "Simulations", "simulations.html"),
    ("calculators", "Calculators", "calculators.html"),
    ("solvers", "Interactive solvers", "solvers.html"),
    ("exam-practice", "Exam practice", "exam-practice.html"),
    ("cheatsheets", "Cheatsheets", "cheatsheets.html"),
    ("workthroughs", "Workthroughs", "workthroughs.html"),
    ("notebooks", "Notebooks", "notebooks.html"),
    ("key-points", "Key points", "pages/key-points.html"),
    ("exam-cross-reference", "Exam cross-reference", "pages/exam-cross-reference.html"),
    ("curriculum-map", "Curriculum map", "pages/curriculum-map.html"),
    ("problem-types", "Problem types", "pages/problem-types.html"),
    ("notes", "Notes", "pages/notes.html"),
    ("search", "Search", "search.html"),
    ("derivations", "Derivations", "derivations.html"),
    ("formula-explorer", "Formula explorer", "formula-explorer.html"),
)


def _root_prefix(depth: int) -> str:
    return "../" * depth


def _page_title(title: str) -> str:
    return f"{title} · 01017 Discrete Mathematics"


def _render_nav(active: str, depth: int) -> str:
    prefix = _root_prefix(depth)
    items = []
    for key, label, target in NAV_ITEMS:
        current = ' aria-current="page"' if key == active else ""
        items.append(
            f'<li><a href="{prefix}{target}"{current}>{html.escape(label)}</a></li>'
        )
    return f'<nav class="site-nav" aria-label="Primary"><ul>{"".join(items)}</ul></nav>'


def render_base_page(
    *,
    title: str,
    description: str,
    body: str,
    active: str,
    depth: int = 0,
    body_class: str = "",
    extra_head: str = "",
    extra_scripts: str = "",
) -> str:
    """Render the shared shell used by every generated page."""
    prefix = _root_prefix(depth)
    css_href = f"{prefix}assets/css/site.css"
    index_js_href = f"{prefix}assets/js/search-index.js"
    site_js_href = f"{prefix}assets/js/site.js"
    root_attr = prefix
    theme_init = (
        "(()=>{try{const saved=localStorage.getItem('dm-theme');"
        "if(saved==='light'||saved==='dark')document.documentElement.dataset.theme=saved;}"
        "catch(e){}})();"
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(description, quote=True)}">
  <meta name="color-scheme" content="dark light">
  <title>{html.escape(_page_title(title))}</title>
  <link rel="stylesheet" href="{css_href}">
  <script>{theme_init}</script>
  {extra_head}
</head>
<body class="{html.escape(body_class, quote=True)}" data-root-prefix="{root_attr}">
  <a class="skip-link" href="#main-content">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{prefix}index.html" aria-label="01017 Discrete Mathematics home">
        <span class="brand-mark">01017</span>
        <span>Discrete Mathematics</span>
      </a>
      {_render_nav(active, depth)}
      <div class="header-tools">
        <div class="search-box" role="search">
          <label class="visually-hidden" for="site-search">Search exams and topics</label>
          <input id="site-search" type="search" placeholder="Search exams and topics…"
            autocomplete="off" spellcheck="false" aria-controls="search-results"
            aria-expanded="false" aria-describedby="search-help"
            role="combobox" aria-autocomplete="list" aria-haspopup="listbox">
          <span id="search-help" class="visually-hidden">
            Results update as you type. Press slash to focus this box.
          </span>
          <ul id="search-results" class="search-results" role="listbox"
            aria-label="Search results" hidden></ul>
        </div>
        <button id="theme-toggle" class="theme-toggle" type="button"
          aria-label="Switch color theme" aria-pressed="false">
          <span aria-hidden="true">◐</span><span class="theme-label">Theme</span>
        </button>
        <span id="theme-status" class="visually-hidden" role="status"
          aria-live="polite" aria-atomic="true"></span>
      </div>
    </div>
  </header>
  <main id="main-content" tabindex="-1">
    {body}
  </main>
  <footer class="site-footer">
    <div>
      <strong>01017 Discrete Mathematics</strong>
      <p>Offline-first study notes, worked exam solutions, and calculator guidance.</p>
    </div>
    <nav aria-label="Footer">
      <a href="{prefix}exams.html">Exam archive</a>
      <a href="{prefix}topics.html">Topic guides</a>
      <a href="{prefix}calculators.html">Calculators</a>
      <a href="{prefix}notebooks.html">Notebooks</a>
    </nav>
  </footer>
  <script src="{index_js_href}"></script>
  <script src="{site_js_href}"></script>
  {extra_scripts}
</body>
</html>
"""


def _render_breadcrumbs(items: Sequence[tuple[str, str]], depth: int) -> str:
    prefix = _root_prefix(depth)
    rendered = []
    for index, (label, target) in enumerate(items):
        if index == len(items) - 1:
            rendered.append(f'<li aria-current="page">{html.escape(label)}</li>')
        else:
            rendered.append(
                f'<li><a href="{prefix}{target}">{html.escape(label)}</a></li>'
            )
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(rendered)}</ol></nav>'


def _render_topic_tags(tags: Sequence[str], depth: int) -> str:
    if not tags:
        return ""
    prefix = _root_prefix(depth)
    controlled = set(CONTROLLED_TOPICS)
    rendered = []
    for tag in sorted(set(tags)):
        if tag in controlled:
            rendered.append(
                f'<a class="tag" href="topic-{html.escape(tag, quote=True)}.html">'
                f"{html.escape(tag.replace('-', ' '))}</a>"
            )
        else:
            rendered.append(f'<span class="tag">{html.escape(tag)}</span>')
    return f'<div class="tag-list" aria-label="Topics and tags">{"".join(rendered)}</div>'


def _render_options(options: Sequence[str], correct_answer: str | None) -> str:
    if not options:
        return ""
    rendered = []
    normalized_correct = (correct_answer or "").strip().casefold()
    for option in options:
        is_correct = bool(normalized_correct) and option.strip().casefold() == normalized_correct
        classes = "option correct" if is_correct else "option"
        marker = (
            '<span class="answer-marker">Correct answer</span>'
            if is_correct
            else ""
        )
        rendered.append(
            f'<li class="{classes}"><span class="option-text">'
            f"{render_inline(option)}</span>{marker}</li>"
        )
    return f'<ol class="options">{"".join(rendered)}</ol>'


def _render_solution_steps(steps: Sequence[str]) -> str:
    if not steps:
        return '<p class="missing-content">Solution steps are still being prepared.</p>'
    rendered = "".join(f"<li>{render_inline(step)}</li>" for step in steps)
    return f'<ol class="solution-steps">{rendered}</ol>'


def _render_question(
    exam: Exam,
    question: Question,
    index: int,
    depth: int,
    workthroughs: Sequence[Workthrough] = (),
) -> str:
    prefix = _root_prefix(depth)
    difficulty = html.escape(question.difficulty)
    options = _render_options(question.options, question.correct_answer)
    answer_text = (
        render_inline(question.correct_answer)
        if question.correct_answer
        else '<span class="missing-content">Correct answer not yet available.</span>'
    )

    parts = []
    for part in question.parts:
        part_options = _render_options(part.options, part.correct_option)
        part_answer = (
            f"<p><strong>Correct answer:</strong> {render_inline(part.correct_option)}</p>"
            if part.correct_option
            else ""
        )
        parts.append(
            f'<section class="question-part"><h4>{render_inline(part.label)}</h4>'
            f"{part_options}<div class=\"answer-block\">{part_answer}"
            f"<h5>Worked solution</h5>{_render_solution_steps(part.solution)}"
            "</div></section>"
        )

    calculator = ""
    if question.calculator:
        calculator_name = question.calculator
        call = (
            calculator_name
            if "(" in calculator_name
            else f"{calculator_name}(...)  # supply the arguments from the question"
        )
        calculator = (
            '<details class="calculator-call"><summary>Calculator</summary>'
            f"<pre><code>from discrete_tools import {html.escape(calculator_name.split('(')[0])}"
            f"\n\n{html.escape(call)}</code></pre>"
            '<p class="hint">The topic guide shows the exact arguments and interpretation.</p>'
            "</details>"
        )

    previous_link = ""
    next_link = ""
    if index > 0:
        previous = exam.questions[index - 1]
        previous_link = (
            f'<a class="question-nav previous" href="#{html.escape(previous.id, quote=True)}">'
            f"← Previous: {html.escape(plain_text(previous.statement)[:70])}</a>"
        )
    if index + 1 < len(exam.questions):
        following = exam.questions[index + 1]
        next_link = (
            f'<a class="question-nav next" href="#{html.escape(following.id, quote=True)}">'
            f"Next: {html.escape(plain_text(following.statement)[:70])} →</a>"
        )

    tags = _render_topic_tags([*question.topic, *question.tags], depth)

    workthrough_link = ""
    for workthrough in workthroughs:
        if workthrough.question_id == question.id:
            workthrough_link = (
                f'<p class="workthrough-link no-print"><a href="workthrough-{html.escape(workthrough.slug, quote=True)}.html">'
                "📖 Guided workthrough →</a></p>"
            )
            break
    return f"""
<article class="question" id="{html.escape(question.id, quote=True)}" data-question-id="{html.escape(question.id, quote=True)}">
  <header class="question-header">
    <h2 class="question-number">Question {question.number}</h2>
    <span class="difficulty difficulty-{difficulty}">{difficulty}</span>
  </header>
  <div class="question-statement">{render_inline(question.statement)}</div>
  {options}
  {"".join(parts)}
  <section class="answer-block">
    <h3>Correct answer</h3>
    <p class="correct-answer">{answer_text}</p>
    <h3>Worked solution</h3>
    {_render_solution_steps(question.solution)}
  </section>
  {calculator}
  {tags}
  {workthrough_link}
  <nav class="question-pagination" aria-label="Question navigation">
    {previous_link}
    {next_link}
  </nav>
</article>
"""


def render_exam_page(
    exam: Exam,
    depth: int = 1,
    exams: Sequence[Exam] = (),
    workthroughs: Sequence[Workthrough] = (),
) -> str:
    prefix = _root_prefix(depth)
    exam_sequence = sorted(exams, key=lambda item: item.exam_id) or [exam]
    current_exam_index = next(
        (
            index
            for index, candidate in enumerate(exam_sequence)
            if candidate.exam_id == exam.exam_id
        ),
        0,
    )
    previous_exam_link = ""
    next_exam_link = ""
    if current_exam_index > 0:
        previous_exam = exam_sequence[current_exam_index - 1]
        previous_exam_link = (
            f'<a class="exam-nav previous" '
            f'href="exam-{html.escape(previous_exam.exam_id, quote=True)}.html">'
            f"← Previous exam: {html.escape(previous_exam.title)}</a>"
        )
    if current_exam_index + 1 < len(exam_sequence):
        next_exam = exam_sequence[current_exam_index + 1]
        next_exam_link = (
            f'<a class="exam-nav next" '
            f'href="exam-{html.escape(next_exam.exam_id, quote=True)}.html">'
            f"Next exam: {html.escape(next_exam.title)} →</a>"
        )
    exam_pagination = ""
    if previous_exam_link or next_exam_link:
        exam_pagination = (
            '<nav class="exam-pagination no-print" aria-label="Exam navigation">'
            f"{previous_exam_link}{next_exam_link}</nav>"
        )
    if exam.questions:
        toc = "".join(
            f'<li><a href="#{html.escape(question.id, quote=True)}">'
            f"Q{question.number}: {html.escape(plain_text(question.statement)[:90])}</a></li>"
            for question in exam.questions
        )
        toc_html = f'<nav class="question-toc" aria-labelledby="toc-title"><h2 id="toc-title">Questions</h2><ol>{toc}</ol></nav>'
        questions = "".join(
            _render_question(exam, question, index, depth, workthroughs)
            for index, question in enumerate(exam.questions)
        )
    else:
        toc_html = ""
        questions = (
            '<section class="empty-state"><h2>Questions are still being prepared</h2>'
            "<p>This exam page is linked from the archive and will update automatically when "
            "the structured question bank lands.</p></section>"
        )

    metadata = []
    if exam.term:
        metadata.append(f"<dt>Term</dt><dd>{html.escape(exam.term)}</dd>")
    if exam.source:
        metadata.append(f"<dt>Source</dt><dd>{html.escape(exam.source)}</dd>")
    if exam.answer_key_note:
        metadata.append(
            f"<dt>Answer format</dt><dd>{html.escape(exam.answer_key_note)}</dd>"
        )
    metadata_html = f"<dl class=\"exam-meta\">{''.join(metadata)}</dl>" if metadata else ""

    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Exams", "exams.html"), (exam.exam_id.upper(), "")),
        depth,
    )
    body = f"""
{breadcrumbs}
<header class="page-header exam-header">
  <p class="eyebrow">Exam archive</p>
  <h1>{html.escape(exam.title)}</h1>
  <p class="lede">Attempt the questions first, then reveal the reasoned solutions.</p>
  {metadata_html}
</header>
<div class="exam-toolbar toolbar no-print" aria-label="Exam controls">
  <button type="button" data-action="toggle-solutions" aria-pressed="false">
    Hide all solutions
  </button>
  <button type="button" data-action="print-exam">Print exam paper</button>
  <button type="button" data-action="print-key">Print answer key</button>
  <a class="button-link" href="{prefix}exams.html">← All exams</a>
</div>
{exam_pagination}
<div class="print-only print-heading">
  <h1>{html.escape(exam.title)}</h1>
  <p>{html.escape(exam.term)}</p>
</div>
{toc_html}
<div class="question-list">
  {questions}
</div>
"""
    return render_base_page(
        title=exam.title,
        description=f"Exam questions, answers, and worked solutions for {exam.title}.",
        body=body,
        active="exams",
        depth=depth,
        body_class="exam-page",
    )


def render_topic_page(
    topic: Topic,
    topics: Sequence[Topic],
    exams: Sequence[Exam],
    depth: int = 1,
    guides: Sequence[Guide] = (),
    cheatsheets: Sequence[Cheatsheet] = (),
) -> str:
    prefix = _root_prefix(depth)
    sidebar_items = "".join(
        f'<li><a class="{"active" if item.slug == topic.slug else ""}" '
        f'href="topic-{html.escape(item.slug, quote=True)}.html">'
        f"{html.escape(item.title)}</a></li>"
        for item in topics
    )
    practice = []
    for exam in exams:
        for question in exam.questions:
            if topic.slug in question.topic:
                practice.append(
                    f'<li><a href="exam-{html.escape(exam.exam_id, quote=True)}.html'
                    f'#{html.escape(question.id, quote=True)}">'
                    f"{html.escape(exam.exam_id.upper())} · Q{question.number}</a>"
                    f"<span>{html.escape(plain_text(question.statement)[:150])}</span></li>"
                )
    practice_html = (
        f'<section class="practice-list"><h2>Practice questions</h2><ul>{"".join(practice)}</ul></section>'
        if practice
        else '<section class="practice-list"><h2>Practice questions</h2>'
        "<p>No linked exam questions are available yet.</p></section>"
    )
    placeholder = ""
    if topic.is_placeholder:
        placeholder = (
            '<p class="notice"><strong>Content pending:</strong> this stable page will be '
            "replaced automatically when the topic guide lands.</p>"
        )
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Topics", "topics.html"), (topic.title, "")),
        depth,
    )
    related_guides = [guide for guide in guides if topic.slug in guide.topics]
    guides_html = ""
    if related_guides:
        items = "".join(
            f'<li><a href="guide-{html.escape(guide.slug, quote=True)}.html">'
            f"<strong>{html.escape(guide.title)}</strong></a>"
            f"<span>{html.escape(_guide_summary(guide, 150))}</span></li>"
            for guide in related_guides
        )
        guides_html = (
            '<section class="related-guides"><h2>Guided walkthroughs</h2>'
            f"<ul>{items}</ul></section>"
        )
    topic_heading = (
        ""
        if re.search(r"<h1(?:\s|>)", topic.html)
        else f"<h1>{html.escape(topic.title)}</h1>"
    )
    cheatsheet = next(
        (item for item in cheatsheets if item.slug == topic.slug), None
    )
    cheatsheet_html = ""
    if cheatsheet is not None:
        cheatsheet_html = (
            f'<section class="related-cheatsheet"><h2>Topic cheatsheet</h2>'
            f'<p><a href="cheatsheet-{html.escape(cheatsheet.slug, quote=True)}.html">'
            f"Open the {html.escape(cheatsheet.title)}</a></p></section>"
        )
    body = f"""
{breadcrumbs}
<div class="topic-layout">
  <article class="topic-content">
    <header class="page-header">
      <p class="eyebrow">Topic guide</p>
      {topic_heading}
    </header>
    {placeholder}
    {topic.html}
    {cheatsheet_html}
    {guides_html}
    {practice_html}
    <p class="back-link no-print"><a href="{prefix}topics.html">← All topic guides</a></p>
  </article>
  <aside class="topic-sidebar" aria-labelledby="topic-sidebar-title">
    <p id="topic-sidebar-title">All topics</p>
    <ul>{sidebar_items}</ul>
  </aside>
</div>
"""
    return render_base_page(
        title=topic.title,
        description=f"Key facts, formulas, worked examples, and exam traps for {topic.title}.",
        body=body,
        active="topics",
        depth=depth,
        body_class="topic-page",
    )


_SUMMARY_MATH_RE = re.compile(
    r"\$\$(?P<display>.*?)\$\$"
    r"|\$(?!\$)(?P<inline>.*?)\$"
    r"|\\\((?P<paren>.*?)\\\)"
    r"|\\\[(?P<bracket>.*?)\\\]",
    re.DOTALL,
)


def _latex_to_plain_text(latex: str) -> str:
    """Render a LaTeX fragment as short readable plain text.

    Used for summaries, which are shown as plain prose rather than as
    rendered mathematics, so the markup has to be flattened again.
    """
    rendered = _render_math_fragment(latex)
    rendered = re.sub(r"<sup>(.*?)</sup>", r"^\1", rendered)
    rendered = re.sub(r"<sub>(.*?)</sub>", r"_\1", rendered)
    rendered = html.unescape(rendered)
    rendered = re.sub(r"\s+", " ", rendered).strip()
    return rendered


def _guide_summary(guide: Guide, limit: int = 220) -> str:
    """A short plain-text summary of a guide, taken from its own prose.

    Mathematics in the prose is flattened to readable plain text so the
    summary never leaks raw LaTeX or a stray ``$`` into the page.
    """
    for block in guide.markdown.split("\n\n"):
        candidate = block.strip()
        if not candidate or candidate.startswith("#"):
            continue
        if candidate.startswith("```") or candidate.startswith("<details"):
            continue
        candidate = re.sub(r"^\s*[-*]\s+", "", candidate)
        candidate = candidate.replace("\n", " ")

        def flatten(match: re.Match[str]) -> str:
            for group in ("display", "inline", "paren", "bracket"):
                body = match.group(group)
                if body is not None:
                    return _latex_to_plain_text(body)
            return ""

        # Emphasis markers are only stripped outside of maths, so that
        # subscripts such as ``a_1`` survive intact.
        parts: list[str] = []
        cursor = 0
        for match in _SUMMARY_MATH_RE.finditer(candidate):
            parts.append(re.sub(r"[*_`]", "", candidate[cursor : match.start()]))
            parts.append(flatten(match))
            cursor = match.end()
        parts.append(re.sub(r"[*_`]", "", candidate[cursor:]))
        candidate = "".join(parts)
        candidate = re.sub(r"\s+", " ", candidate).strip()
        if len(candidate) < 40:
            continue
        return candidate[:limit].rsplit(" ", 1)[0] + "…"
    return "A guided walkthrough of a problem type that shows up on the exam."


def _guide_topic_links(topics: Sequence[str], depth: int) -> str:
    prefix = _root_prefix(depth)
    rendered = [
        f'<a class="tag" href="topic-{html.escape(topic, quote=True)}.html">'
        f"{html.escape(topic.replace('-', ' '))}</a>"
        for topic in topics
    ]
    if not rendered:
        return ""
    return f'<div class="tag-list" aria-label="Related topics">{"".join(rendered)}</div>'


def render_guide_page(
    guide: Guide,
    guides: Sequence[Guide],
    topics: Sequence[Topic],
    exams: Sequence[Exam],
    simulations: Sequence[Simulation],
    depth: int = 1,
) -> str:
    prefix = _root_prefix(depth)
    topic_titles = {topic.slug: topic.title for topic in topics}
    practice = []
    for exam in exams:
        for question in exam.questions:
            if guide.topics and not set(question.topic) & set(guide.topics):
                continue
            practice.append(
                f'<li><a href="exam-{html.escape(exam.exam_id, quote=True)}.html'
                f'#{html.escape(question.id, quote=True)}">'
                f"{html.escape(exam.exam_id.upper())} · Q{question.number}</a>"
                f"<span>{html.escape(plain_text(question.statement)[:150])}</span></li>"
            )
    practice_html = (
        f'<section class="practice-list"><h2>Exam questions on this topic</h2>'
        f'<ul>{"".join(practice)}</ul></section>'
        if practice
        else ""
    )
    related = [
        item for item in guides if item.slug != guide.slug and set(item.topics) & set(guide.topics)
    ]
    related_html = ""
    if related:
        cards = "".join(
            f'<li><a href="guide-{html.escape(item.slug, quote=True)}.html">'
            f"<strong>{html.escape(item.title)}</strong></a>"
            f"<span>{html.escape(_guide_summary(item, 150))}</span></li>"
            for item in related
        )
        related_html = (
            '<section class="related-guides"><h2>Related walkthroughs</h2>'
            f"<ul>{cards}</ul></section>"
        )
    simulation_html = ""
    for simulation in simulations:
        if simulation.slug != guide.simulation:
            continue
        simulation_html = (
            f'<section class="guide-simulation"><h2>Interactive simulation</h2>'
            f'<p>{html.escape(simulation.description)}</p>'
            f'<iframe src="../simulations/{html.escape(simulation.slug, quote=True)}.html" '
            f'title="{html.escape(simulation.title, quote=True)}" loading="lazy"></iframe>'
            f'<p><a href="../simulations/{html.escape(simulation.slug, quote=True)}.html">'
            "Open the simulation in its own tab</a></p></section>"
        )
    topic_links = _guide_topic_links(guide.topics, depth)
    topic_names = ", ".join(topic_titles.get(topic, topic) for topic in guide.topics)
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Guides", "guides.html"), (guide.title, "")),
        depth,
    )
    guide_heading = (
        ""
        if re.search(r"<h1(?:\s|>)", guide.html)
        else f"<h1>{html.escape(guide.title)}</h1>"
    )
    body = f"""
{breadcrumbs}
<article class="guide-content">
  <header class="page-header">
    <p class="eyebrow">Guided walkthrough</p>
    {guide_heading}
    {topic_links}
  </header>
  {guide.html}
  {simulation_html}
  {related_html}
  {practice_html}
  <p class="back-link no-print"><a href="{prefix}guides.html">← All guided walkthroughs</a></p>
</article>
"""
    description = (
        f"Worked walkthrough of {guide.title}"
        + (f" for {topic_names}." if topic_names else ".")
    )
    return render_base_page(
        title=guide.title,
        description=description,
        body=body,
        active="guides",
        depth=depth,
        body_class="guide-page",
    )


def render_guides_index(guides: Sequence[Guide], topics: Sequence[Topic]) -> str:
    topic_titles = {topic.slug: topic.title for topic in topics}
    cards = []
    for guide in guides:
        chips = "".join(
            f'<a class="tag" href="pages/topic-{html.escape(topic, quote=True)}.html">'
            f"{html.escape(topic_titles.get(topic, topic))}</a>"
            for topic in guide.topics
        )
        cards.append(
            f'<li class="guide-card"><h2><a href="pages/guide-{html.escape(guide.slug, quote=True)}.html">'
            f"{html.escape(guide.title)}</a></h2>"
            f'<p>{html.escape(_guide_summary(guide))}</p>'
            + (f'<div class="tag-list">{chips}</div>' if chips else "")
            + "</li>"
        )
    listing = (
        f'<ul class="guide-grid">{"".join(cards)}</ul>'
        if cards
        else "<p>No guided walkthroughs have been added yet.</p>"
    )
    body = f"""
<div class="page-header">
  <p class="eyebrow">Guided walkthroughs</p>
  <h1>Guided workthroughs</h1>
  <p class="lede">Each walkthrough takes one exam problem type from the question
  through the method, a fully worked solution, the traps to avoid, and the
  calculator snippet that does the arithmetic for you.</p>
</div>
{listing}
"""
    return render_base_page(
        title="Guided workthroughs",
        description=(
            "Guided walkthroughs with worked solutions for the most common "
            "01017 Discrete Mathematics exam problem types."
        ),
        body=body,
        active="guides",
        depth=0,
        body_class="guides-page",
    )


def render_simulations_page(simulations: Sequence[Simulation]) -> str:
    if simulations:
        blocks = []
        for simulation in simulations:
            blocks.append(
                f'<section class="simulation-card">'
                f"<h2>{html.escape(simulation.title)}</h2>"
                f"<p>{html.escape(simulation.description)}</p>"
                f'<iframe src="simulations/{html.escape(simulation.slug, quote=True)}.html" '
                f'title="{html.escape(simulation.title, quote=True)}" loading="lazy"></iframe>'
                f'<p><a href="simulations/{html.escape(simulation.slug, quote=True)}.html">'
                "Open in a new tab</a></p></section>"
            )
        listing = "".join(blocks)
    else:
        listing = "<p>No simulations have been added yet.</p>"
    body = f"""
<div class="page-header">
  <p class="eyebrow">Interactive</p>
  <h1>Simulations</h1>
  <p class="lede">Small interactive models of the ideas that are hard to see on
  paper. Everything runs locally in your browser — no network access needed.</p>
</div>
{listing}
"""
    return render_base_page(
        title="Simulations",
        description="Interactive simulations for the 01017 Discrete Mathematics course.",
        body=body,
        active="guides",
        depth=0,
        body_class="simulations-page",
    )


def render_search_page() -> str:
    """Render the dedicated search results page with content-type filtering."""
    body = f"""
<header class="page-header">
  <p class="eyebrow">Search</p>
  <h1>Search results</h1>
  <p class="lede">Search every exam question, topic guide, walkthrough, simulation,
  cheatsheet, and calculator in the archive. Use the filters below to show only the
  kind of content you want to see.</p>
</header>

<section class="search-controls" aria-labelledby="search-controls-title">
  <h2 id="search-controls-title" class="visually-hidden">Search and filters</h2>
  <div class="search-input-wrap">
    <label for="search-query" class="visually-hidden">Search query</label>
    <input id="search-query" type="search" placeholder="Search everything…"
      autocomplete="off" spellcheck="false" role="combobox" aria-autocomplete="list"
      aria-controls="search-results-list">
    <button id="clear-search" type="button">Clear</button>
  </div>
  <div class="filter-chips" role="group" aria-label="Content type">
    <span class="filter-label" style="font-weight:700; font-size:0.8rem; color:var(--muted); margin-right:0.4rem;">Content type:</span>
    <button class="filter-chip active" data-type="all">All</button>
    <button class="filter-chip" data-type="question">Questions</button>
    <button class="filter-chip" data-type="topic">Topics</button>
    <button class="filter-chip" data-type="guide">Guides</button>
    <button class="filter-chip" data-type="simulation">Simulations</button>
    <button class="filter-chip" data-type="cheatsheet">Cheatsheets</button>
    <button class="filter-chip" data-type="workthrough">Workthroughs</button>
    <button class="filter-chip" data-type="derivation">Derivations</button>
    <button class="filter-chip" data-type="formula-explorer">Formula explorer</button>
  </div>
  <p class="result-count" id="result-count">0 results</p>
</section>

<ul id="search-results-list" class="search-results-list" role="listbox" aria-label="Search results"></ul>
<p id="no-results" class="search-message hidden">No matches found for your query and filters.</p>
"""
    prefix = _root_prefix(0)
    return render_base_page(
        title="Search",
        description="Search every exam question, topic guide, walkthrough, simulation, cheatsheet, and calculator.",
        body=body,
        active="search",
        depth=0,
        body_class="search-page",
        extra_scripts=f'<script src="{prefix}assets/js/search-page.js"></script>',
    )


def _content_card(item_title: str, item_url: str, description: str) -> str:
    return (
        f'<a class="start-card" href="{html.escape(item_url, quote=True)}">'
        f"<h2>{html.escape(item_title)}</h2>"
        f"<p>{html.escape(description)}</p><span>Open →</span></a>"
    )


def render_cheatsheets_index(cheatsheets: Sequence[Cheatsheet]) -> str:
    cards = []
    for cheatsheet in cheatsheets:
        snippet = plain_text(cheatsheet.markdown)[:180]
        cards.append(
            f'<article class="index-card cheatsheet-card"><p class="eyebrow">Cheatsheet</p>'
            f'<h2><a href="pages/cheatsheet-{html.escape(cheatsheet.slug, quote=True)}.html">'
            f"{html.escape(cheatsheet.title)}</a></h2>"
            f"<p>{html.escape(snippet)}…</p>"
            f'<a class="button-link" href="pages/cheatsheet-{html.escape(cheatsheet.slug, quote=True)}.html">'
            "Open cheatsheet</a></article>"
        )
    listing = (
        f'<section class="index-grid" aria-label="Cheatsheet list">{"".join(cards)}</section>'
        if cards
        else '<div class="empty-state"><h2>No cheatsheets yet</h2>'
        "<p>Topic cheatsheets will appear here as they are added.</p></div>"
    )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Topic cheatsheets</p>
  <h1>Cheatsheets</h1>
  <p class="lede">One-page reference sheets for each course topic: definitions,
  formulas, identities, worked techniques, and the traps that appear as
  distractors.</p>
</header>
{listing}
"""
    return render_base_page(
        title="Cheatsheets",
        description="One-page cheatsheets for every 01017 Discrete Mathematics topic.",
        body=body,
        active="cheatsheets",
        depth=0,
        body_class="cheatsheets-page",
    )


def render_cheatsheet_page(cheatsheet: Cheatsheet, depth: int = 1) -> str:
    prefix = _root_prefix(depth)
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Cheatsheets", "cheatsheets.html"), (cheatsheet.title, "")),
        depth,
    )
    body = f"""
{breadcrumbs}
<article class="cheatsheet-content">
  <header class="page-header">
    <p class="eyebrow">Cheatsheet</p>
    <h1>{html.escape(cheatsheet.title)}</h1>
  </header>
  {_rewrite_content_links(cheatsheet.html)}
  <p class="back-link no-print"><a href="{prefix}cheatsheets.html">← All cheatsheets</a></p>
</article>
"""
    description = f"Cheatsheet for {cheatsheet.title} — 01017 Discrete Mathematics."
    return render_base_page(
        title=cheatsheet.title,
        description=description,
        body=body,
        active="cheatsheets",
        depth=depth,
        body_class="cheatsheet-page",
    )


def render_workthroughs_index(workthroughs: Sequence[Workthrough]) -> str:
    cards = []
    for workthrough in workthroughs:
        snippet = plain_text(workthrough.markdown)[:180]
        cards.append(
            f'<article class="index-card workthrough-card"><p class="eyebrow">Workthrough</p>'
            f'<h2><a href="pages/workthrough-{html.escape(workthrough.slug, quote=True)}.html">'
            f"{html.escape(workthrough.title)}</a></h2>"
            f"<p>{html.escape(snippet)}…</p>"
            f'<a class="button-link" href="pages/workthrough-{html.escape(workthrough.slug, quote=True)}.html">'
            "Open workthrough</a></article>"
        )
    listing = (
        f'<section class="index-grid" aria-label="Workthrough list">{"".join(cards)}</section>'
        if cards
        else '<div class="empty-state"><h2>No workthroughs yet</h2>'
        "<p>Guided workthroughs will appear here as they are added.</p></div>"
    )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Guided workthroughs</p>
  <h1>Workthroughs</h1>
  <p class="lede">Each workthrough takes one exam question through the method,
  a fully worked solution (including the formulae used), and the common traps
  to avoid.</p>
</header>
{listing}
"""
    return render_base_page(
        title="Workthroughs",
        description="Guided workthroughs for 01017 Discrete Mathematics exam questions.",
        body=body,
        active="workthroughs",
        depth=0,
        body_class="workthroughs-page",
    )


def render_workthrough_page(
    workthrough: Workthrough,
    exams: Sequence[Exam],
    depth: int = 1,
) -> str:
    prefix = _root_prefix(depth)
    # Link back to the exam question this workthrough guides.
    exam_link = ""
    question_label = workthrough.question_id
    for exam in sorted(exams, key=lambda item: item.exam_id):
        for question in exam.questions:
            if question.id == workthrough.question_id:
                exam_link = (
                    f'<a href="exam-{html.escape(exam.exam_id, quote=True)}.html'
                    f'#{html.escape(question.id, quote=True)}">'
                    f"{html.escape(exam.exam_id.upper())} · Q{question.number}</a>"
                )
                question_label = f"Q{question.number}"
                break
        if exam_link:
            break
    back = (
        f'<p class="back-link no-print"><a href="{prefix}workthroughs.html">'
        "← All workthroughs</a></p>"
    )
    exam_ref = (
        f'<p class="question-ref no-print">Guides {html.escape(question_label)}'
        + (f" — {exam_link}" if exam_link else "")
        + "</p>"
    )
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Workthroughs", "workthroughs.html"), (workthrough.title, "")),
        depth,
    )
    body = f"""
{breadcrumbs}
<article class="workthrough-content">
  <header class="page-header">
    <p class="eyebrow">Guided workthrough</p>
    <h1>{html.escape(workthrough.title)}</h1>
    {exam_ref}
  </header>
  {_rewrite_content_links(workthrough.html)}
  {back}
</article>
"""
    description = (
        f"Guided workthrough of {workthrough.title}"
        + (f" ({question_label})." if question_label != workthrough.question_id else ".")
    )
    return render_base_page(
        title=workthrough.title,
        description=description,
        body=body,
        active="workthroughs",
        depth=depth,
        body_class="workthrough-page",
    )


def render_derivation_page(title: str, body_html: str, depth: int = 1) -> str:
    """Render a derivation page from pre-processed HTML content."""
    prefix = _root_prefix(depth)
    back = (
        f'<p class="back-link no-print"><a href="{prefix}index.html">'
        "← Home</a></p>"
    )
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Derivations", "derivations.html"), (title, "")), depth
    )
    body = f"""
{breadcrumbs}
<article class="derivation-content">
  <header class="page-header">
    <p class="eyebrow">Derivation</p>
    <h1>{html.escape(title)}</h1>
  </header>
  {body_html}
  {back}
</article>
"""
    return render_base_page(
        title=f"Derivation: {title}",
        description=f"Derivation of {title}.",
        body=body,
        active="derivations",
        depth=depth,
        body_class="derivation-page",
    )


def render_formula_explorer_page(title: str, body_html: str, depth: int = 1) -> str:
    """Render a formula-explorer page from pre-processed HTML content."""
    prefix = _root_prefix(depth)
    back = (
        f'<p class="back-link no-print"><a href="{prefix}index.html">'
        "← Home</a></p>"
    )
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Formula explorer", "formula-explorer.html"), (title, "")), depth
    )
    body = f"""
{breadcrumbs}
<article class="formula-explorer-content">
  <header class="page-header">
    <p class="eyebrow">Formula explorer</p>
    <h1>{html.escape(title)}</h1>
  </header>
  {body_html}
  {back}
</article>
"""
    return render_base_page(
        title=f"Formula explorer: {title}",
        description=f"Formula explorer for {title}.",
        body=body,
        active="formula-explorer",
        depth=depth,
        body_class="formula-explorer-page",
    )


def render_derivations_index(derivations: Sequence[Derivation]) -> str:
    """Render the root-level derivations index page."""
    cards = []
    for derivation in sorted(derivations, key=lambda item: item.slug):
        snippet = plain_text(derivation.markdown)[:180]
        cards.append(
            f'<article class="index-card derivation-card"><p class="eyebrow">Derivation</p>'
            f'<h2><a href="derivations/{html.escape(derivation.slug, quote=True)}.html">'
            f"{html.escape(derivation.title)}</a></h2>"
            f"<p>{html.escape(snippet)}…</p>"
            f'<a class="button-link" href="derivations/{html.escape(derivation.slug, quote=True)}.html">'
            "Open derivation</a></article>"
        )
    listing = (
        f'<section class="index-grid" aria-label="Derivation list">{"".join(cards)}</section>'
        if cards
        else '<div class="empty-state"><h2>No derivations yet</h2>'
        "<p>Worked derivations will appear here as they are added.</p></div>"
    )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Derivations</p>
  <h1>Derivations</h1>
  <p class="lede">Worked derivations of the core identities and theorems used across the
  01017 Discrete Mathematics course: De Morgan’s laws, quantifier negation, contrapositive,
  Euclid’s lemma, Bézout’s identity, the division algorithm, and more.</p>
</header>
{listing}
"""
    return render_base_page(
        title="Derivations",
        description="Worked derivations of core 01017 Discrete Mathematics identities and theorems.",
        body=body,
        active="derivations",
        depth=0,
        body_class="derivations-page",
    )


def render_formula_explorer_index(formula_explorers: Sequence[FormulaExplorer]) -> str:
    """Render the root-level formula-explorer index page."""
    cards = []
    for explorer in sorted(formula_explorers, key=lambda item: item.slug):
        snippet = plain_text(explorer.markdown)[:180]
        cards.append(
            f'<article class="index-card formula-explorer-card"><p class="eyebrow">Formula explorer</p>'
            f'<h2><a href="formula-explorer/{html.escape(explorer.slug, quote=True)}.html">'
            f"{html.escape(explorer.title)}</a></h2>"
            f"<p>{html.escape(snippet)}…</p>"
            f'<a class="button-link" href="formula-explorer/{html.escape(explorer.slug, quote=True)}.html">'
            "Open formula explorer</a></article>"
        )
    listing = (
        f'<section class="index-grid" aria-label="Formula explorer list">{"".join(cards)}</section>'
        if cards
        else '<div class="empty-state"><h2>No formula-explorer pages yet</h2>'
        "<p>Formula-explorer reference pages will appear here as they are added.</p></div>"
    )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Formula explorer</p>
  <h1>Formula explorer</h1>
  <p class="lede">Reference pages collecting the core formulas and inference rules for each
  course topic, with the variables, conditions, and derivations behind each one.</p>
</header>
{listing}
"""
    return render_base_page(
        title="Formula explorer",
        description="Formula-explorer reference pages for 01017 Discrete Mathematics topics.",
        body=body,
        active="formula-explorer",
        depth=0,
        body_class="formula-explorer-page",
    )


def render_curriculum_map_page(curriculum: dict[str, object], depth: int = 1) -> str:
    """Render the curriculum map page from the machine-readable week plan."""
    prefix = _root_prefix(depth)
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Curriculum map", "")), depth
    )
    course = str(curriculum.get("course", "01017 Discrete Mathematics"))
    institution = str(curriculum.get("institution", ""))
    term = str(curriculum.get("term", ""))
    source = str(curriculum.get("source", ""))

    exam = curriculum.get("exam", {})
    exam_format = str(exam.get("format", ""))
    weighting = exam.get("weighting", {})
    exam_weight = str(weighting.get("exam", ""))
    homework_weight = str(weighting.get("mandatory_homeworks", ""))
    pensum_rule = str(exam.get("pensum_rule", ""))

    exam_rules = exam.get("rules", [])
    rules_html = "".join(
        f"<li>{html.escape(str(rule))}</li>" for rule in exam_rules if isinstance(rule, str)
    )

    textbooks = curriculum.get("textbooks", [])
    textbook_rows = ""
    if isinstance(textbooks, list):
        textbook_rows = "".join(
            f"<tr><td>{html.escape(str(book.get('id', '')))}</td>"
            f"<td>{html.escape(str(book.get('title', '')))}</td>"
            f"<td>{html.escape(str(book.get('author', '')))}</td>"
            f"<td>{html.escape(str(book.get('edition_note', '')))}</td></tr>"
            for book in textbooks if isinstance(book, dict)
        )

    weeks = curriculum.get("weeks", [])
    week_rows = ""
    if isinstance(weeks, list):
        for week in weeks:
            if not isinstance(week, dict):
                continue
            topics = week.get("topics", [])
            topic_links = "".join(
                f'<a href="topic-{html.escape(str(t), quote=True)}.html">'
                f"{html.escape(str(t))}</a>"
                for t in topics if isinstance(t, str)
            ) or "—"
            rosen_sections = week.get("rosen_sections", [])
            sections = ", ".join(str(s) for s in rosen_sections if isinstance(s, str)) or "—"
            week_rows += (
                f"<tr>"
                f"<td>{html.escape(str(week.get('week', '')))}</td>"
                f"<td>{html.escape(str(week.get('date', '')))}</td>"
                f"<td>{html.escape(str(week.get('topic', '')))}</td>"
                f"<td>{sections}</td>"
                f"<td>{topic_links}</td>"
                f"<td><strong>{html.escape(str(week.get('priority', '')))}</strong></td>"
                f"</tr>"
            )

    body = f"""
{breadcrumbs}
<header class="page-header">
  <p class="eyebrow">Curriculum map</p>
  <h1>Course curriculum — {html.escape(course)}</h1>
</header>
<section class="curriculum-meta">
  <p><strong>Institution:</strong> {html.escape(institution)}</p>
  <p><strong>Term:</strong> {html.escape(term)}</p>
  <p><strong>Source:</strong> <a href="{html.escape(source, quote=True)}">{html.escape(source)}</a></p>
</section>
<section class="curriculum-exam">
  <h2>Exam format</h2>
  <p>{html.escape(exam_format)}</p>
  {'<ul>' + rules_html + '</ul>' if rules_html else ''}
  <p><strong>Exam weighting:</strong> {html.escape(exam_weight)}</p>
  <p><strong>Mandatory homeworks:</strong> {html.escape(homework_weight)}</p>
  <p><strong>Pensum rule:</strong> {html.escape(pensum_rule)}</p>
</section>
<section class="curriculum-textbooks">
  <h2>Textbooks</h2>
  <table>
    <thead><tr><th>Id</th><th>Title</th><th>Author</th><th>Edition note</th></tr></thead>
    <tbody>{textbook_rows}</tbody>
  </table>
</section>
<section class="curriculum-weeks">
  <h2>Week-by-week map</h2>
  <table>
    <thead><tr><th>Week</th><th>Date</th><th>Topic</th><th>Rosen sections</th><th>Course topics</th><th>Priority</th></tr></thead>
    <tbody>{week_rows}</tbody>
  </table>
</section>
<p class="back-link no-print"><a href="{prefix}index.html">← Back to home</a></p>
"""
    description = (
        f"Week-by-week curriculum map for {course} — exam format, textbooks, "
        "and teaching weeks mapped to course topics."
    )
    return render_base_page(
        title="Curriculum map",
        description=description,
        body=body,
        active="curriculum-map",
        depth=depth,
        body_class="curriculum-map-page",
    )


def render_problem_types_page(problem_types: list[dict[str, object]], depth: int = 1) -> str:
    """Render the problem types page from the machine-readable taxonomy."""
    prefix = _root_prefix(depth)
    breadcrumbs = _render_breadcrumbs(
        (("Home", "index.html"), ("Problem types", "")), depth
    )
    cards = []
    for ptype in problem_types:
        if not isinstance(ptype, dict):
            continue
        pid = str(ptype.get("id", ""))
        name = str(ptype.get("name", ""))
        topic = str(ptype.get("topic", ""))
        keywords = ptype.get("keywords", [])
        signals = ptype.get("signals", [])
        method = str(ptype.get("method", ""))
        traps = ptype.get("traps", [])
        calculator = str(ptype.get("calculator") or "")
        guide = str(ptype.get("guide") or "")
        keywords_html = ", ".join(
            html.escape(str(k)) for k in keywords if isinstance(k, str)
        )
        signals_html = "".join(
            f"<li>{render_inline(str(s))}</li>" for s in signals if isinstance(s, str)
        )
        traps_html = "".join(
            f"<li>{render_inline(str(t))}</li>" for t in traps if isinstance(t, str)
        )
        calc_html = (
            f'<p><strong>Calculator:</strong> <code>{html.escape(calculator)}</code></p>'
            if calculator
            else ""
        )
        guide_html = (
            f'<p><strong>Related guide:</strong> {html.escape(guide)}</p>' if guide else ""
        )
        parts = [
            f'<article class="problem-type-card" id="pt-{html.escape(pid)}">',
            f"<h3>{html.escape(name)}</h3>",
            f'<p><strong>Topic:</strong> {html.escape(topic)}</p>',
            f'<p><strong>Keywords:</strong> {html.escape(keywords_html)}</p>',
        ]
        if calc_html:
            parts.append(calc_html)
        if guide_html:
            parts.append(guide_html)
        parts.append(f"<h4>Method</h4><p>{render_inline(method)}</p>")
        if signals_html:
            parts.append(f"<h4>Signals</h4><ul>{signals_html}</ul>")
        if traps_html:
            parts.append(f"<h4>Traps</h4><ul>{traps_html}</ul>")
        parts.append("</article>")
        cards.append("".join(parts))
    listing = (
        f'<section class="index-grid" aria-label="Problem types">{"".join(cards)}</section>'
        if cards
        else '<div class="empty-state"><h2>No problem types yet</h2>'
        "<p>The problem-type taxonomy will appear here as it is added.</p></div>"
    )
    body = f"""
{breadcrumbs}
<header class="page-header">
  <p class="eyebrow">Problem types</p>
  <h1>Problem-type taxonomy</h1>
  <p class="lede">Each entry describes a recurring exam-question shape: the keywords and
  signals that identify it, the method to apply, the common traps, and any linked
  calculator or guided walkthrough.</p>
</header>
{listing}
<p class="back-link no-print"><a href="{prefix}index.html">← Back to home</a></p>
"""
    description = (
        "Problem-type taxonomy for 01017 Discrete Mathematics — recurring exam-question "
        "shapes, with keywords, signals, methods, traps, and linked calculators."
    )
    return render_base_page(
        title="Problem types",
        description=description,
        body=body,
        active="problem-types",
        depth=depth,
        body_class="problem-types-page",
    )


def _render_doc_page(title: str, markdown_text: str, active: str, depth: int = 1) -> str:
    """Render a documentation page from markdown, fixing relative ``.md`` links."""
    prefix = _root_prefix(depth)
    # Fix relative markdown links that point at source files rather than generated pages.
    # ``problem_types.md`` lives in documentation/ but the generated page is pages/problem-types.html.
    # ``../data/`` links point at the repo root; from website/pages/ they need one more level up.
    content = markdown_text.replace("](problem_types.md)", "](problem-types.html)")
    content = content.replace("](../data/", "]](../../data/")
    content = render_markdown(content)
    content = _rewrite_content_links(content)
    body = f"""
<header class="page-header">
  <p class="eyebrow">{html.escape(title)}</p>
  <h1>{html.escape(title)}</h1>
</header>
<article class="doc-content">{content}</article>
<p class="back-link no-print"><a href="{prefix}index.html">← Back to home</a></p>
"""
    return render_base_page(
        title=title,
        description=f"{title} — 01017 Discrete Mathematics.",
        body=body,
        active=active,
        depth=depth,
        body_class=f"{active}-page",
    )


def render_notes_page(overview_markdown: str, notes_markdown: str, depth: int = 1) -> str:
    """Render the notes page from the two documentation sources."""
    combined = (
        "# Notes — 01017 Discrete Mathematics\n\n"
        + overview_markdown.strip()
        + "\n\n---\n\n"
        + notes_markdown.strip()
        + "\n"
    )
    return _render_doc_page("Notes", combined, "notes", depth)


def render_key_points_page(key_points_markdown: str, depth: int = 1) -> str:
    """Render the key points page from ``docs/key-points.md`` (read from disk)."""
    return _render_doc_page("Key points", key_points_markdown, "key-points", depth)


def render_exam_cross_reference_page(cross_reference_markdown: str, depth: int = 1) -> str:
    """Render the exam cross-reference page from ``docs/exam-cross-reference.md`` (read from disk)."""
    return _render_doc_page("Exam cross-reference", cross_reference_markdown, "exam-cross-reference", depth)


def render_index_page(
    exams: Sequence[Exam],
    topics: Sequence[Topic],
    question_count: int,
) -> str:
    key_sections = []
    for item in KEY_POINTS:
        topic = str(item["topic"])
        title = str(item["title"])
        bullets = item["bullets"]
        assert isinstance(bullets, tuple)
        bullet_html = "".join(f"<li>{html.escape(str(bullet))}</li>" for bullet in bullets)
        key_sections.append(
            f'<article class="key-card"><h3><a href="pages/topic-{html.escape(topic, quote=True)}.html">'
            f"{html.escape(title)}</a></h3><ul>{bullet_html}</ul></article>"
        )
    cards = (
        ("Exams", "exams.html", f"{question_count} searchable questions with worked solutions."),
        ("Topics", "topics.html", f"{len(topics)} focused guides covering every course topic."),
        ("Guides", "guides.html", "Guided walkthroughs with worked solutions for common problems."),
        ("Simulations", "simulations.html", "Interactive models of the ideas that are hard to see on paper."),
        ("Calculators", "calculators.html", "Verified helpers from discrete_tools.py."),
        ("Interactive solvers", "solvers.html", "25 browser-based calculators that show their working."),
        ("Cheatsheets", "cheatsheets.html", "One-page reference sheets for every course topic."),
        ("Workthroughs", "workthroughs.html", "Guided workthroughs for individual exam questions."),
        ("Notebooks", "notebooks.html", "Hands-on practice for local Jupyter use."),
    )
    card_html = "".join(
        f'<a class="start-card" href="{target}"><h2>{html.escape(title)}</h2>'
        f"<p>{html.escape(description)}</p><span>Open →</span></a>"
        for title, target, description in cards
    )
    body = f"""
<header class="hero">
  <p class="eyebrow">DTU course 01017</p>
  <h1>Discrete Mathematics, solved and searchable</h1>
  <p class="lede">This offline-first study companion covers the course’s logic, sets,
  functions, number theory, counting, relations, graphs, and polynomial toolkit. It brings
  together past exam questions, reasoned solutions, topic summaries, and calculator guidance
  so you can move from recognition to a reproducible derivation under exam pressure.</p>
  <p class="exam-format"><strong>Exam format:</strong> 3-hour multiple-choice exam,
  one correct answer per question, with no negative marking.</p>
  <div class="hero-search">
    <label for="home-search">Search the complete archive</label>
    <input id="home-search" type="search" placeholder="Try totient, Cantor, hypercube, Bézout…"
      autocomplete="off" aria-controls="home-search-results"
      role="combobox" aria-autocomplete="list" aria-haspopup="listbox"
      aria-expanded="false">
    <ul id="home-search-results" class="search-results" role="listbox" aria-label="Search results"></ul>
  </div>
</header>
<section class="start-grid" aria-labelledby="start-title">
  <h2 id="start-title">Start here</h2>
  <div class="cards">{card_html}</div>
</section>
<section class="key-points" aria-labelledby="key-title">
  <h2 id="key-title">Exam-priority key points</h2>
  <p>Every controlled topic has a compact summary here and a full guide one click away.</p>
  <div class="key-grid">{"".join(key_sections)}</div>
</section>
"""
    return render_base_page(
        title="Study guide",
        description=(
            "Searchable study notes, past exam questions, worked solutions, and calculator "
            "guidance for DTU course 01017 Discrete Mathematics."
        ),
        body=body,
        active="home",
        depth=0,
        body_class="home-page",
    )


def render_exams_index(exams: Sequence[Exam], question_count: int) -> str:
    if exams:
        cards = []
        for exam in exams:
            cards.append(
                f'<article class="index-card"><h2><a href="pages/exam-{html.escape(exam.exam_id, quote=True)}.html">'
                f"{html.escape(exam.title)}</a></h2>"
                f"<p>{html.escape(exam.term or 'Term not recorded')}</p>"
                f"<p>{len(exam.questions)} questions · "
                f"{'ready to practise' if exam.questions else 'content pending'}</p>"
                f'<a class="button-link" href="pages/exam-{html.escape(exam.exam_id, quote=True)}.html">Open exam</a>'
                "</article>"
            )
        exam_cards = "".join(cards)
    else:
        exam_cards = (
            '<div class="empty-state"><h2>Exam pages are being prepared</h2>'
            "<p>The archive will populate automatically as the structured question bank lands.</p></div>"
        )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Global question search</p>
  <h1>Past exams</h1>
  <p class="lede">Search every statement, option, answer, solution, and topic from the header.
  Click a result to jump directly to the question.</p>
</header>
<section class="archive-intro" aria-label="Archive summary">
  <p><strong>{len(exams)}</strong> exams</p>
  <p><strong>{question_count}</strong> questions</p>
  <p><strong>100%</strong> linked answers and solutions</p>
</section>
<section class="index-grid" aria-label="Exam list">{exam_cards}</section>
"""
    return render_base_page(
        title="Exam archive",
        description="Searchable past exams and complete worked solutions for 01017.",
        body=body,
        active="exams",
        depth=0,
        body_class="exams-index search-page",
    )


def render_topics_index(topics: Sequence[Topic]) -> str:
    cards = []
    for topic in topics:
        status = "Content pending" if topic.is_placeholder else "Complete guide"
        snippet = plain_text(topic.markdown)[:180]
        cards.append(
            f'<article class="index-card topic-card"><p class="eyebrow">{status}</p>'
            f'<h2><a href="pages/topic-{html.escape(topic.slug, quote=True)}.html">'
            f"{html.escape(topic.title)}</a></h2>"
            f"<p>{html.escape(snippet)}…</p>"
            f'<a class="button-link" href="pages/topic-{html.escape(topic.slug, quote=True)}.html">Open guide</a>'
            "</article>"
        )
    body = f"""
<header class="page-header">
  <p class="eyebrow">14-topic course map</p>
  <h1>Topic guides</h1>
  <p class="lede">Each guide combines recognition cues, formulas, a worked example,
  calculator use, and the traps that appear as distractors.</p>
</header>
<section class="index-grid topic-index" aria-label="Topic list">{"".join(cards)}</section>
"""
    return render_base_page(
        title="Topic guides",
        description="Fourteen concise study guides for DTU 01017 Discrete Mathematics.",
        body=body,
        active="topics",
        depth=0,
        body_class="topics-index search-page",
    )


def render_calculators_page(
    source_details: dict[str, dict[str, str]],
    warnings: list[str],
) -> str:
    categories = []
    documented_names = set()
    for category in CALCULATOR_GUIDES:
        functions = []
        for guide in category["functions"]:
            assert isinstance(guide, dict)
            name = str(guide["name"])
            details = source_details.get(name)
            if details is None:
                warnings.append(
                    f"Calculator guide omits {name}: no matching public function in discrete_tools.py"
                )
                continue
            documented_names.add(name)
            purpose = str(guide["purpose"])
            exam_use = str(guide["exam_use"])
            example = str(guide["example"])
            functions.append(
                f'<article class="calculator-card" id="calculator-{html.escape(name, quote=True)}">'
                f"<h3><code>{html.escape(name)}</code></h3>"
                f"<p>{html.escape(purpose)}</p>"
                f'<p><strong>Exam use:</strong> {html.escape(exam_use)}</p>'
                "<details><summary>Source signature and docstring</summary>"
                f"<pre><code>{html.escape(details['signature'])}</code></pre>"
                f"<p>{html.escape(details['docstring'])}</p></details>"
                "<h4>Example</h4>"
                f"<pre><code>from discrete_tools import {html.escape(name)}\n\n"
                f"{html.escape(example)}</code></pre>"
                "</article>"
            )
        categories.append(
            f'<section class="calculator-category"><h2>{html.escape(str(category["category"]))}</h2>'
            f"{''.join(functions)}</section>"
        )

    inventory = []
    for name in sorted(source_details):
        if name in documented_names:
            continue
        details = source_details[name]
        inventory.append(
            f'<article class="source-function"><h3><code>{html.escape(name)}</code></h3>'
            f"<pre><code>{html.escape(details['signature'])}</code></pre>"
            f"<p>{html.escape(details['docstring'])}</p></article>"
        )

    body = f"""
<header class="page-header">
  <p class="eyebrow">Source-backed reference</p>
  <h1>Discrete Mathematics calculators</h1>
  <p class="lede">These helpers live in <code>src/discrete_tools.py</code>. The summaries below
  were checked against their current signatures and implementations. Examples assume that
  <code>src/</code> is on Python’s import path.</p>
  <p class="notice"><strong>Dependency note:</strong> the two extended-Euclidean table helpers
  import <code>polars</code> when called; install it if your environment does not already include it.</p>
  <p class="notice"><strong>Want to compute instead of read?</strong> Open the
  <a href="solvers.html">interactive solvers</a>: 25 browser-based calculators for the same
  operations, each one showing its working and the matching Python call.</p>
</header>
{"".join(categories)}
<section class="calculator-category source-inventory">
  <h2>Other public helpers</h2>
  <p>These functions are also available. Their exact source signature and current docstring are
  reproduced below; consult the linked topic guide for usage.</p>
  {''.join(inventory)}
</section>
"""
    return render_base_page(
        title="Calculators",
        description="Source-accurate guide to the discrete_tools.py calculator library.",
        body=body,
        active="calculators",
        depth=0,
        body_class="calculators-page",
    )


def render_solvers_page() -> str:
    """Render the interactive, browser-based problem solvers page.

    The page itself is deliberately thin: ``assets/js/calculators.js`` mounts
    every calculator into ``#calculators-root`` at load time, so the whole
    thing keeps working straight from the file system with no network access.
    """
    body = """
<header class="page-header">
  <p class="eyebrow">Interactive calculators</p>
  <h1>Discrete Mathematics solvers</h1>
  <p class="lede">All solvers run offline in your browser — no network, no build step, no CDN.
  Each one mirrors a function in <code>src/discrete_tools.py</code>, and the Python equivalent is
  shown under every result so you can cross-check against the course library.</p>
  <p class="notice"><strong>Tip:</strong> these are for checking your own working. If you can
  reproduce the result by hand, you will have learnt the method rather than the answer.</p>
</header>
<div id="calculators-root"></div>
<section class="calculator-category source-inventory">
  <h2>Prefer Python?</h2>
  <p>The same operations are available as importable helpers in <code>src/discrete_tools.py</code>.
  The <a href="calculators.html">calculator reference</a> lists every public function with its
  signature, docstring, and a worked example. The
  <a href="notebooks.html">notebooks</a> show the same helpers used in longer worked solutions.</p>
</section>
"""
    return render_base_page(
        title="Interactive solvers",
        description=(
            "Browser-based discrete mathematics solvers for DTU course 01017: combinatorics, "
            "modular arithmetic, graphs, logic, induction, and polynomials."
        ),
        body=body,
        active="solvers",
        depth=0,
        body_class="calculators-page",
        extra_scripts='  <script src="assets/js/calculators.js"></script>',
    )


def render_exam_practice_page(
    exams: Sequence[Exam],
    workthroughs: Sequence[Workthrough],
    topics: Sequence[Topic],
) -> str:
    """Render the exam-practice interface.

    The page lists every exam question with its statement first and the answer
    hidden. Each question offers progressive hints (one solution step at a
    time), a complete-solution reveal, and links to the guided workthrough,
    topic guide and calculator notebook. Filtering by topic, difficulty and
    exam runs entirely in the browser against the embedded question data, so
    the page works offline straight from the file system.
    """
    # Index workthroughs by question id so each card can link to its guide.
    workthrough_by_question: dict[str, Workthrough] = {}
    for workthrough in workthroughs:
        workthrough_by_question[workthrough.question_id] = workthrough

    topic_titles = {topic.slug: topic.title for topic in topics}

    cards: list[str] = []
    for exam in sorted(exams, key=lambda item: item.exam_id):
        for question in sorted(exam.questions, key=lambda item: item.number):
            qid = html.escape(question.id, quote=True)
            statement_html = render_inline(question.statement)
            options_html = _render_options(question.options, question.correct_answer)
            steps_html = _render_solution_steps(question.solution)
            answer_html = (
                f'<p class="correct-answer">{render_inline(question.correct_answer or "")}</p>'
                if question.correct_answer
                else '<p class="correct-answer missing-content">'
                "Correct answer not yet available.</p>"
            )
            difficulty_class = f"difficulty-{question.difficulty}"
            topic_badges = "".join(
                f'<span class="badge topic-badge">{html.escape(topic_titles.get(t, t.replace("-", " ")))}</span>'
                for t in sorted(set(question.topic))
            )
            tag_badges = "".join(
                f'<span class="badge">{html.escape(tag)}</span>'
                for tag in sorted(set(question.tags))
            )

            workthrough = workthrough_by_question.get(question.id)
            workthrough_url = ""
            if workthrough is not None:
                workthrough_url = (
                    f'pages/workthrough-{html.escape(workthrough.slug, quote=True)}.html'
                )
            topic_url = ""
            if question.topic:
                topic_url = (
                    f'pages/topic-{html.escape(question.topic[0], quote=True)}.html'
                )
            notebook_name = TOPIC_TO_NOTEBOOK.get(question.topic[0]) if question.topic else None
            notebook_url = f"notebooks/{html.escape(notebook_name, quote=True)}" if notebook_name else ""

            solution_json = html.escape(
                json.dumps(question.solution, ensure_ascii=False), quote=True
            )
            answer_json = html.escape(
                json.dumps(question.correct_answer or "", ensure_ascii=False), quote=True
            )
            options_json = html.escape(
                json.dumps(question.options, ensure_ascii=False), quote=True
            )

            cards.append(
                f'<article class="practice-question" '
                f'data-question-id="{qid}" '
                f'data-exam="{html.escape(exam.exam_id, quote=True)}" '
                f'data-topics="{html.escape(" ".join(question.topic), quote=True)}" '
                f'data-difficulty="{html.escape(question.difficulty, quote=True)}" '
                f'data-solution="{solution_json}" '
                f'data-answer="{answer_json}" '
                f'data-options="{options_json}">'
                f'<header class="practice-header">'
                f'<span class="badge exam-badge">{html.escape(exam.exam_id.upper())}</span>'
                f'<span class="badge {difficulty_class}">{question.difficulty.capitalize()}</span>'
                f'<h3 class="practice-number">Question {question.number}</h3>'
                f'</header>'
                f'<div class="question-statement">{statement_html}</div>'
                f'{options_html}'
                f'<div class="practice-meta">{topic_badges}{tag_badges}</div>'
                f'<button type="button" class="reveal-hint" data-action="reveal-hint">'
                "Reveal hint</button>"
                f'<button type="button" class="reveal-solution" data-action="reveal-solution">'
                "Reveal complete solution</button>"
                f'<div class="hint-zone" hidden>'
                f'{steps_html}'
                f'</div>'
                f'<div class="solution-zone" hidden>'
                f'{answer_html}'
                f'{steps_html}'
                f'</div>'
                f'<div class="practice-links no-print">'
                + (f'<a href="{workthrough_url}" class="button-link">📖 Guided workthrough →</a>'
                   if workthrough_url else "")
                + (f'<a href="{topic_url}" class="button-link">📘 Topic guide →</a>'
                   if topic_url else "")
                + (f'<a href="{notebook_url}" class="button-link">💻 Open notebook →</a>'
                   if notebook_url else "")
                + f'</div>'
                f'</article>'
            )

    listing = (
        f'<div class="practice-grid" aria-label="Practice questions">{"".join(cards)}</div>'
        if cards
        else '<div class="empty-state"><h2>No practice questions available</h2>'
        "<p>The exam-practice interface populates automatically from the question bank.</p></div>"
    )

    # Filter chips built from the actual question data.
    all_topics = sorted(
        {t for exam in exams for question in exam.questions for t in question.topic}
    )
    all_difficulties = sorted(
        {question.difficulty for exam in exams for question in exam.questions}
    )
    all_exams = sorted({exam.exam_id for exam in exams})
    topic_filters = "".join(
        f'<label><input type="checkbox" name="topic" value="{html.escape(t, quote=True)}">'
        f'{html.escape(topic_titles.get(t, t.replace("-", " ")))}</label> '
        for t in all_topics
    )
    difficulty_filters = "".join(
        f'<label><input type="radio" name="difficulty" value="{html.escape(d, quote=True)}">'
        f'{d.capitalize()}</label> '
        for d in all_difficulties
    )
    exam_filters = "".join(
        f'<label><input type="radio" name="exam" value="{html.escape(e, quote=True)}">'
        f'{html.escape(e.upper())}</label> '
        for e in all_exams
    )

    body = f"""
<header class="page-header">
  <p class="eyebrow">Exam practice</p>
  <h1>Practise exam questions</h1>
  <p class="lede">Attempt each question before revealing the answer. Reveal hints one
  step at a time, then the complete worked solution. Each question links to its
  guided walkthrough, topic guide and calculator notebook.</p>
</header>
<section class="practice-filters">
  <div class="filter-group">
    <strong>Topic</strong>
    <div class="filter-chips">{topic_filters or '<span class="filter-none">All topics</span>'}</div>
  </div>
  <div class="filter-group">
    <strong>Difficulty</strong>
    <div class="filter-chips">
      <label><input type="radio" name="difficulty" value="" checked> Any</label>
      {difficulty_filters}
    </div>
  </div>
  <div class="filter-group">
    <strong>Exam</strong>
    <div class="filter-chips">
      <label><input type="radio" name="exam" value="" checked> Any</label>
      {exam_filters}
    </div>
  </div>
  <button type="button" class="button-link" data-action="reset-filters">Reset filters</button>
  <p class="filter-count" id="practice-filter-count"></p>
</section>
{listing}
"""

    return render_base_page(
        title="Exam practice",
        description=(
            "Practise 01017 Discrete Mathematics exam questions: statement first, "
            "progressive hints, complete worked solutions, and links to walkthroughs, "
            "topic guides and notebooks."
        ),
        body=body,
        active="exam-practice",
        depth=0,
        body_class="exam-practice-page",
        extra_scripts=r"""
  <script>
(function () {
  "use strict";

  var cards = Array.prototype.slice.call(
    document.querySelectorAll(".practice-question")
  );
  var countEl = document.getElementById("practice-filter-count");

  function resetCard(card) {
    var hintZone = card.querySelector(".hint-zone");
    var solutionZone = card.querySelector(".solution-zone");
    var hintBtn = card.querySelector('[data-action="reveal-hint"]');
    var solBtn = card.querySelector('[data-action="reveal-solution"]');
    if (hintZone) hintZone.hidden = true;
    if (solutionZone) solutionZone.hidden = true;
    if (hintBtn) hintBtn.hidden = false;
    if (solBtn) solBtn.hidden = false;
    card.hidden = false;
  }

  function revealNextStep(card) {
    var hintZone = card.querySelector(".hint-zone");
    var steps = hintZone ? hintZone.querySelectorAll(".solution-steps > li") : [];
    var solutionZone = card.querySelector(".solution-zone");
    var revealed = Number(card.dataset.revealed || 0);
    if (revealed >= steps.length) {
      // All steps shown: fall through to complete solution.
      revealCompleteSolution(card);
      return;
    }
    var step = steps[revealed];
    if (step) step.hidden = false;
    card.dataset.revealed = String(revealed + 1);
    if (Number(card.dataset.revealed) >= steps.length) {
      var hintBtn = card.querySelector('[data-action="reveal-hint"]');
      if (hintBtn) hintBtn.hidden = true;
    }
    if (solutionZone) solutionZone.hidden = false;
  }

  function revealCompleteSolution(card) {
    var solutionZone = card.querySelector(".solution-zone");
    var hintBtn = card.querySelector('[data-action="reveal-hint"]');
    var solBtn = card.querySelector('[data-action="reveal-solution"]');
    if (solutionZone) solutionZone.hidden = false;
    if (hintBtn) hintBtn.hidden = true;
    if (solBtn) solBtn.hidden = true;
    var hintZone = card.querySelector(".hint-zone");
    if (hintZone) {
      var steps = hintZone.querySelectorAll(".solution-steps > li");
      steps.forEach(function (step) { step.hidden = false; });
    }
    card.dataset.solved = "true";
  }

  function initCard(card) {
    card.dataset.revealed = "0";
    var hintBtn = card.querySelector('[data-action="reveal-hint"]');
    var solBtn = card.querySelector('[data-action="reveal-solution"]');
    if (hintBtn) {
      hintBtn.addEventListener("click", function () {
        revealNextStep(card);
      });
    }
    if (solBtn) {
      solBtn.addEventListener("click", function () {
        revealCompleteSolution(card);
      });
    }
  }

  cards.forEach(initCard);

  function matchesFilters(card) {
    var topicInputs = document.querySelectorAll(
      '.practice-filters input[name="topic"]:checked'
    );
    var difficultyInput = document.querySelector(
      '.practice-filters input[name="difficulty"]:checked'
    );
    var examInput = document.querySelector(
      '.practice-filters input[name="exam"]:checked'
    );

    var topics = (card.dataset.topics || "").split(/\s+/).filter(Boolean);
    var difficulty = card.dataset.difficulty || "";
    var exam = card.dataset.exam || "";

    if (topicInputs.length) {
      var selected = Array.prototype.map.call(topicInputs, function (i) {
        return i.value;
      });
      if (!topics.some(function (t) { return selected.indexOf(t) !== -1; })) {
        return false;
      }
    }
    if (difficultyInput && difficultyInput.value && difficultyInput.value !== difficulty) {
      return false;
    }
    if (examInput && examInput.value && examInput.value !== exam) {
      return false;
    }
    return true;
  }

  function applyFilters() {
    var visible = 0;
    cards.forEach(function (card) {
      var ok = matchesFilters(card);
      card.hidden = !ok;
      if (ok) {
        resetCard(card);
        visible += 1;
      }
    });
    if (countEl) {
      countEl.textContent = visible + " question" + (visible === 1 ? "" : "s") + " shown.";
    }
  }

  document.querySelectorAll('.practice-filters input').forEach(function (input) {
    input.addEventListener("change", applyFilters);
  });
  var resetBtn = document.querySelector('[data-action="reset-filters"]');
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      document.querySelectorAll('.practice-filters input').forEach(function (input) {
        if (input.name === "topic") input.checked = false;
        else input.checked = false;
      });
      // Re-check the "Any" radios.
      var anyRadios = document.querySelectorAll(
        '.practice-filters input[value=""]'
      );
      anyRadios.forEach(function (r) { r.checked = true; });
      applyFilters();
    });
  });

  applyFilters();
})();
  </script>
""",
    )


def _notebook_description(path: Path) -> str:
    curated = {
        "01071_seed_notebook.ipynb": (
            "Reference formulas and calculator reminders for the course."
        )
    }
    if path.name in curated:
        return curated[path.name]
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return "Jupyter notebook; open it locally to inspect the cells."
    for cell in payload.get("cells", []):
        if not isinstance(cell, dict) or cell.get("cell_type") != "markdown":
            continue
        source = cell.get("source", "")
        text = " ".join(source) if isinstance(source, list) else str(source)
        raw_lines = text.splitlines()
        title = ""
        paragraph: list[str] = []
        for raw_line in raw_lines:
            line = raw_line.strip()
            if not line:
                if paragraph:
                    break
                continue
            if not title and line.startswith("#"):
                title = line.lstrip("#").strip()
                continue
            if title:
                paragraph.append(line)
        if not paragraph:
            if title:
                return f"{title} — reference notes and worked examples for the course."
            continue
        description = plain_text(" ".join(paragraph))
        if not description:
            continue
        if len(description) > 220:
            description = description[:217].rstrip() + "…"
        return description
    return "Jupyter notebook with worked examples and exercises."


def render_notebooks_page(root: Path) -> str:
    notebook_dir = root / "notebooks"
    notebooks = sorted(notebook_dir.glob("*.ipynb")) if notebook_dir.exists() else []
    cards = []
    for notebook in notebooks:
        cards.append(
            f'<article class="index-card notebook-card"><h2>{html.escape(notebook.stem.replace("_", " "))}</h2>'
            f"<p>{html.escape(_notebook_description(notebook))}</p>"
            f'<p><a href="../notebooks/{html.escape(notebook.name, quote=True)}">'
            f"{html.escape(notebook.name)}</a> → open locally</p></article>"
        )
    notebook_cards = (
        "".join(cards)
        if cards
        else '<div class="empty-state"><h2>Notebooks are being prepared</h2>'
        "<p>The notebook links will appear here as they land.</p></div>"
    )
    body = f"""
<header class="page-header">
  <p class="eyebrow">Hands-on practice</p>
  <h1>Jupyter notebooks</h1>
  <p class="lede">Use the notebooks for executable examples, self-checks, and deeper practice.
  They are designed to run locally and complement the browser-based study pages.</p>
</header>
<section class="notebook-instructions">
  <h2>Run locally</h2>
  <ol>
    <li>Create or activate a Python environment with <code>sympy</code>, <code>jupyter</code>,
    and the other dependencies in <code>pyproject.toml</code>.</li>
    <li>From the repository root, start Jupyter:
      <pre><code>uv run jupyter lab</code></pre>
    </li>
    <li>Run the notebook cells from top to bottom and compare each result with the worked
    exam solution on this site.</li>
  </ol>
</section>
<section class="index-grid" aria-label="Available notebooks">{notebook_cards}</section>
"""
    return render_base_page(
        title="Notebooks",
        description="Executable Jupyter notebooks for 01017 Discrete Mathematics.",
        body=body,
        active="notebooks",
        depth=0,
        body_class="notebooks-page",
    )


def render_key_points_markdown() -> str:
    lines = [
        "# 01017 Discrete Mathematics — Exam-priority key points",
        "",
        "This file is generated from the same source as the home-page key list.",
        "",
    ]
    for item in KEY_POINTS:
        topic = str(item["topic"])
        title = str(item["title"])
        bullets = item["bullets"]
        assert isinstance(bullets, tuple)
        lines.append(f"## [{title}](../website/pages/topic-{topic}.html)")
        lines.append("")
        for bullet in bullets:
            lines.append(f"- {bullet}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def _copy_static_assets(website_dir: Path, warnings: list[str]) -> None:
    """Copy the hand-authored CSS and JavaScript into a generated site tree."""
    relative_assets = (
        Path("assets/css/site.css"),
        Path("assets/js/site.js"),
        Path("assets/js/calculators.js"),
    )
    source_root = REPO_ROOT / "website"
    for relative in relative_assets:
        source = source_root / relative
        target = website_dir / relative
        if not source.exists():
            warnings.append(f"Missing static asset: {source}")
            continue
        if source.resolve() == target.resolve():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())

    # Copy notebooks so that notebook links from pages/ (e.g. ../notebooks/foo.ipynb)
    # resolve to website/notebooks/foo.ipynb.
    notebook_source = REPO_ROOT / "notebooks"
    notebook_target = website_dir / "notebooks"
    if notebook_source.exists():
        notebook_target.mkdir(parents=True, exist_ok=True)
        for nb in sorted(notebook_source.glob("*.ipynb")):
            target = notebook_target / nb.name
            if source_resolve := nb.resolve() == target.resolve():
                continue
            target.write_bytes(nb.read_bytes())


def _exam_browse_records(exams: Sequence[Exam]) -> list[dict[str, object]]:
    return [
        {
            "exam_id": exam.exam_id,
            "title": exam.title,
            "term": exam.term,
            "question_count": len(exam.questions),
            "url": f"pages/exam-{exam.exam_id}.html",
        }
        for exam in sorted(exams, key=lambda item: item.exam_id)
    ]


def build_site(root: Path | str = REPO_ROOT) -> BuildSummary:
    """Build the complete static site below *root* and return build statistics."""
    root = Path(root).resolve()
    content_dir = root / "content"
    exams, exam_warnings = load_exams(content_dir)
    topics, topic_warnings = load_topics(content_dir)
    guides, guide_warnings = load_guides(content_dir)
    simulations, simulation_warnings = load_simulations(content_dir)
    cheatsheets, cheatsheet_warnings = load_cheatsheets(content_dir)
    derivations, derivation_warnings = load_derivations(content_dir)
    formula_explorers, formula_explorer_warnings = load_formula_explorer(content_dir)
    workthroughs, workthrough_warnings = load_workthroughs(content_dir)
    curriculum, curriculum_warnings = load_curriculum_map(content_dir)
    problem_types, problem_types_warnings = load_problem_types(content_dir)
    key_points_markdown, key_points_warnings = _read_text_file(root / "docs" / "key-points.md")
    exam_cross_reference_markdown, cross_reference_warnings = _read_text_file(
        root / "docs" / "exam-cross-reference.md"
    )
    overview_markdown, overview_warnings = _read_text_file(
        root / "documentation" / "curriculum_overview.md"
    )
    learning_notes_markdown, learning_notes_warnings = _read_text_file(
        root / "documentation" / "learning-notes.md"
    )
    warnings = [
        *exam_warnings,
        *topic_warnings,
        *guide_warnings,
        *simulation_warnings,
        *cheatsheet_warnings,
        *derivation_warnings,
        *formula_explorer_warnings,
        *workthrough_warnings,
        *curriculum_warnings,
        *problem_types_warnings,
        *key_points_warnings,
        *cross_reference_warnings,
        *overview_warnings,
        *learning_notes_warnings,
    ]

    for topic in topics:
        topic.html = render_markdown(topic.markdown)
    for guide in guides:
        guide.html = _rewrite_content_links(
            render_markdown(guide.markdown), content_dir, warnings, page_title="guides"
        )
    for cheatsheet in cheatsheets:
        cheatsheet.html = _rewrite_content_links(
            render_markdown(cheatsheet.markdown), content_dir, warnings, page_title="cheatsheets"
        )
    for derivation in derivations:
        derivation.html = _rewrite_content_links(
            render_markdown(derivation.markdown),
            content_dir,
            warnings,
            page_title="derivations",
        )
    for explorer in formula_explorers:
        explorer.html = _rewrite_content_links(
            render_markdown(explorer.markdown, strip_leading_digits=True),
            content_dir,
            warnings,
            page_title="formula-explorer",
        )
    for workthrough in workthroughs:
        workthrough.html = _rewrite_content_links(
            render_markdown(workthrough.markdown), content_dir, warnings, page_title="workthroughs"
        )

    website_dir = root / "website"
    pages_dir = website_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    # Only generated question/topic pages live in this directory. Removing them
    # first prevents a renamed or deleted source file from leaving a stale page.
    for stale_page in pages_dir.glob("*.html"):
        stale_page.unlink()

    # Remove stale root-level HTML pages that are no longer generated, so they
    # cannot fail validation with outdated navigation.
    expected_root_pages = {
        "index.html",
        "exams.html",
        "topics.html",
        "calculators.html",
        "solvers.html",
        "exam-practice.html",
        "notebooks.html",
        "guides.html",
        "cheatsheets.html",
        "workthroughs.html",
        "simulations.html",
        "search.html",
        "derivations.html",
        "formula-explorer.html",
    }
    for stale_page in website_dir.glob("*.html"):
        if stale_page.name not in expected_root_pages:
            stale_page.unlink()

    source_details = source_function_details(root / "src" / "discrete_tools.py")
    calculator_warnings: list[str] = []
    calculator_html = render_calculators_page(source_details, calculator_warnings)
    warnings.extend(calculator_warnings)

    question_count = sum(len(exam.questions) for exam in exams)
    source_topics = [topic for topic in topics if not topic.is_placeholder]
    search_records = build_search_records(
        exams, source_topics, guides, simulations, cheatsheets, derivations, formula_explorers, workthroughs
    )

    # Search records for the data- and documentation-backed pages.
    curriculum_weeks = curriculum.get("weeks", []) if isinstance(curriculum, dict) else []
    curriculum_text = " ".join(
        str(w.get("topic", "")) + " " + " ".join(str(c) for c in (w.get("content") or []))
        for w in curriculum_weeks if isinstance(w, dict)
    )
    problem_types_text = " ".join(
        str(pt.get("name", "")) + " " + str(pt.get("topic", "")) + " "
        + " ".join(str(k) for k in (pt.get("keywords") or [])) + " "
        + " ".join(str(s) for s in (pt.get("signals") or [])) + " "
        + str(pt.get("method", ""))
        for pt in problem_types if isinstance(pt, dict)
    )
    notes_text = plain_text(overview_markdown + "\n" + learning_notes_markdown)
    key_points_text = plain_text(key_points_markdown)
    cross_reference_text = plain_text(exam_cross_reference_markdown)
    calculators_text = (
        "Discrete Mathematics calculators: source-backed reference for the discrete_tools.py "
        "helper library, with signatures, docstrings, and worked examples for combinatorics, "
        "modular arithmetic, number theory, relations, graphs, induction, and polynomials."
    )
    solvers_text = (
        "Interactive Discrete Mathematics solvers: 25 browser-based calculators for binomial "
        "coefficients, permutations, modular inverses, linear and simultaneous congruences, the "
        "Chinese remainder theorem, gcd and extended Euclid, pigeonhole bounds, graph counts, "
        "truth tables, induction steps, and polynomial arithmetic."
    )
    search_records.extend(
        [
            {
                "type": "calculators",
                "id": "calculators",
                "title": "Calculators",
                "snippet": "Verified helpers from discrete_tools.py, with signatures and examples.",
                "text": calculators_text,
                "search_text": calculators_text,
                "aliases": ["calculator reference", "discrete_tools", "python helpers"],
                "fields": {"title": "Calculators", "content": calculators_text},
                "tags": ["calculators"],
                "url": "calculators.html",
            },
            {
                "type": "solvers",
                "id": "solvers",
                "title": "Interactive solvers",
                "snippet": (
                    "25 browser-based calculators for combinatorics, modular arithmetic, graphs, "
                    "logic, induction, and polynomials."
                ),
                "text": solvers_text,
                "search_text": solvers_text,
                "aliases": ["interactive calculators", "problem solvers", "compute", "offline"],
                "fields": {"title": "Interactive solvers", "content": solvers_text},
                "tags": ["solvers", "calculators"],
                "url": "solvers.html",
            },
            {
                "type": "exam-practice",
                "id": "exam-practice",
                "title": "Exam practice",
                "snippet": (
                    "Practise exam questions statement-first with progressive hints, complete "
                    "worked solutions, and links to walkthroughs, topic guides and notebooks."
                ),
                "text": (
                    "Exam practice: attempt every 01017 Discrete Mathematics exam question "
                    "statement-first, reveal hints one step at a time, then the complete worked "
                    "solution. Filter by topic, difficulty and exam. Each question links to its "
                    "guided workthrough, topic guide and calculator notebook."
                ),
                "search_text": (
                    "Exam practice: attempt every 01017 Discrete Mathematics exam question "
                    "statement-first, reveal hints one step at a time, then the complete worked "
                    "solution. Filter by topic, difficulty and exam. Each question links to its "
                    "guided workthrough, topic guide and calculator notebook."
                ),
                "aliases": ["practise", "practice questions", "exam practice", "reveal hint"],
                "fields": {
                    "title": "Exam practice",
                    "content": "Exam practice with progressive hints and worked solutions.",
                },
                "tags": ["exam-practice", "practice"],
                "url": "exam-practice.html",
            },
            {
                "type": "curriculum-map",
                "id": "curriculum-map",
                "title": "Curriculum map",
                "snippet": plain_text(curriculum_text)[:260],
                "text": plain_text(curriculum_text),
                "search_text": plain_text(curriculum_text),
                "aliases": [],
                "fields": {"title": "Curriculum map", "content": plain_text(curriculum_text)},
                "tags": ["curriculum-map"],
                "url": "pages/curriculum-map.html",
            },
            {
                "type": "problem-types",
                "id": "problem-types",
                "title": "Problem types",
                "snippet": plain_text(problem_types_text)[:260],
                "text": plain_text(problem_types_text),
                "search_text": plain_text(problem_types_text),
                "aliases": [],
                "fields": {"title": "Problem types", "content": plain_text(problem_types_text)},
                "tags": ["problem-types"],
                "url": "pages/problem-types.html",
            },
            {
                "type": "notes",
                "id": "notes",
                "title": "Notes",
                "snippet": notes_text[:260],
                "text": notes_text,
                "search_text": notes_text,
                "aliases": [],
                "fields": {"title": "Notes", "content": notes_text},
                "tags": ["notes"],
                "url": "pages/notes.html",
            },
            {
                "type": "key-points",
                "id": "key-points",
                "title": "Key points",
                "snippet": key_points_text[:260],
                "text": key_points_text,
                "search_text": key_points_text,
                "aliases": [],
                "fields": {"title": "Key points", "content": key_points_text},
                "tags": ["key-points"],
                "url": "pages/key-points.html",
            },
            {
                "type": "exam-cross-reference",
                "id": "exam-cross-reference",
                "title": "Exam cross-reference",
                "snippet": cross_reference_text[:260],
                "text": cross_reference_text,
                "search_text": cross_reference_text,
                "aliases": [],
                "fields": {"title": "Exam cross-reference", "content": cross_reference_text},
                "tags": ["exam-cross-reference"],
                "url": "pages/exam-cross-reference.html",
            },
        ]
        + [
            {
                "type": "derivation",
                "id": f"derivation-{derivation.slug}",
                "title": f"Derivation: {derivation.title}",
                "snippet": plain_text(derivation.markdown)[:260],
                "text": plain_text(derivation.markdown),
                "search_text": plain_text(derivation.markdown),
                "aliases": [],
                "fields": {"title": derivation.title, "content": plain_text(derivation.markdown)},
                "tags": ["derivation"],
                "url": f"derivations/{derivation.slug}.html",
            }
            for derivation in derivations
        ]
        + [
            {
                "type": "formula-explorer",
                "id": f"formula-explorer-{explorer.slug}",
                "title": f"Formula explorer: {explorer.title}",
                "snippet": plain_text(explorer.markdown)[:260],
                "text": plain_text(explorer.markdown),
                "search_text": plain_text(explorer.markdown),
                "aliases": [],
                "fields": {"title": explorer.title, "content": plain_text(explorer.markdown)},
                "tags": ["formula-explorer"],
                "url": f"formula-explorer/{explorer.slug}.html",
            }
            for explorer in formula_explorers
        ]
    )

    root_pages = {
        "index.html": render_index_page(exams, topics, question_count),
        "exams.html": render_exams_index(exams, question_count),
        "topics.html": render_topics_index(topics),
        "calculators.html": calculator_html,
        "solvers.html": render_solvers_page(),
        "exam-practice.html": render_exam_practice_page(exams, workthroughs, topics),
        "notebooks.html": render_notebooks_page(root),
        "guides.html": render_guides_index(guides, topics),
        "cheatsheets.html": render_cheatsheets_index(cheatsheets),
        "workthroughs.html": render_workthroughs_index(workthroughs),
        "simulations.html": render_simulations_page(simulations),
        "search.html": render_search_page(),
        "derivations.html": render_derivations_index(derivations),
        "formula-explorer.html": render_formula_explorer_index(formula_explorers),
    }
    for filename, content in root_pages.items():
        _write_text(website_dir / filename, content)

    for exam in exams:
        _write_text(
            pages_dir / f"exam-{exam.exam_id}.html",
            render_exam_page(exam, depth=1, exams=exams, workthroughs=workthroughs),
        )
    for topic in topics:
        _write_text(
            pages_dir / f"topic-{topic.slug}.html",
            render_topic_page(
                topic, topics, exams, depth=1, guides=guides, cheatsheets=cheatsheets
            ),
        )
    for guide in guides:
        _write_text(
            pages_dir / f"guide-{guide.slug}.html",
            render_guide_page(guide, guides, topics, exams, simulations, depth=1),
        )
    for cheatsheet in cheatsheets:
        _write_text(
            pages_dir / f"cheatsheet-{cheatsheet.slug}.html",
            render_cheatsheet_page(cheatsheet, depth=1),
        )
    for workthrough in workthroughs:
        _write_text(
            pages_dir / f"workthrough-{workthrough.slug}.html",
            render_workthrough_page(workthrough, exams, depth=1),
        )

    # Individual derivation and formula-explorer pages live in their own
    # subdirectories at the site root (website/derivations/ and
    # website/formula-explorer/), matching the ../derivations/ and
    # ../formula-explorer/ links rewritten in workthrough content.
    derivations_dir = website_dir / "derivations"
    derivations_dir.mkdir(parents=True, exist_ok=True)
    for stale in derivations_dir.glob("*.html"):
        stale.unlink()
    for derivation in derivations:
        _write_text(
            derivations_dir / f"{derivation.slug}.html",
            render_derivation_page(derivation.title, derivation.html, depth=1),
        )

    formula_explorer_dir = website_dir / "formula-explorer"
    formula_explorer_dir.mkdir(parents=True, exist_ok=True)
    for stale in formula_explorer_dir.glob("*.html"):
        stale.unlink()
    for explorer in formula_explorers:
        _write_text(
            formula_explorer_dir / f"{explorer.slug}.html",
            render_formula_explorer_page(explorer.title, explorer.html, depth=1),
        )

    # Data- and documentation-backed pages live in pages/ (depth 1).
    _write_text(
        pages_dir / "curriculum-map.html",
        render_curriculum_map_page(curriculum, depth=1),
    )
    _write_text(
        pages_dir / "problem-types.html",
        render_problem_types_page(problem_types, depth=1),
    )
    _write_text(
        pages_dir / "notes.html",
        render_notes_page(overview_markdown, learning_notes_markdown, depth=1),
    )
    _write_text(
        pages_dir / "key-points.html",
        render_key_points_page(key_points_markdown, depth=1),
    )
    _write_text(
        pages_dir / "exam-cross-reference.html",
        render_exam_cross_reference_page(exam_cross_reference_markdown, depth=1),
    )

    # The simulations are standalone pages: copy them verbatim so they keep
    # working offline straight from the file system.
    simulations_dir = website_dir / "simulations"
    simulations_dir.mkdir(parents=True, exist_ok=True)
    for stale_simulation in simulations_dir.glob("*.html"):
        stale_simulation.unlink()
    for simulation in simulations:
        source = root / simulation.source_path
        try:
            markup = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            warnings.append(f"Could not copy simulation {simulation.slug}: {exc}")
            continue
        _write_text(
            simulations_dir / f"{simulation.slug}.html",
            _repair_simulation_markup(markup),
        )

    index_json = (
        json.dumps(search_records, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    )
    _write_text(website_dir / "search-index.json", index_json)

    embedded_json = json.dumps(
        search_records,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).replace("</", "<\\/")
    embedded_exams = json.dumps(
        _exam_browse_records(exams),
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).replace("</", "<\\/")
    _write_text(
        website_dir / "assets" / "js" / "search-index.js",
        (
            "/* Generated by scripts/build_site.py. */\n"
            f"window.DISCRETE_MATH_SEARCH_INDEX = {embedded_json};\n"
            "window.DM_SEARCH_INDEX = window.DISCRETE_MATH_SEARCH_INDEX;\n"
            "window.SEARCH_INDEX = window.DISCRETE_MATH_SEARCH_INDEX;\n"
            f"window.DISCRETE_MATH_EXAMS = {embedded_exams};\n"
        ),
    )

    _copy_static_assets(website_dir, warnings)

    return BuildSummary(
        exams=len(exams),
        topics=len(source_topics),
        questions=question_count,
        search_records=len(search_records),
        guides=len(guides),
        simulations=len(simulations),
        cheatsheets=len(cheatsheets),
        workthroughs=len(workthroughs),
        warnings=warnings,
    )


class _SiteHTMLParser(HTMLParser):
    """Collect links, anchors, ids, and basic nesting information."""

    _VOID_ELEMENTS = {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "param",
        "source",
        "track",
        "wbr",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.references: list[tuple[str, str]] = []
        self.primary_nav_hrefs: list[str] = []
        self.nesting_errors: list[str] = []
        self._stack: list[str] = []
        self._primary_nav_depth = 0

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = {name: value or "" for name, value in attrs}
        if "id" in attributes:
            self.ids.append(attributes["id"])
        if tag in {"a", "link", "script", "img"}:
            attribute = "href" if tag in {"a", "link"} else "src"
            if attributes.get(attribute):
                self.references.append((attribute, attributes[attribute]))
        if tag == "nav" and attributes.get("aria-label") == "Primary":
            self._primary_nav_depth += 1
        elif tag == "a" and self._primary_nav_depth:
            self.primary_nav_hrefs.append(attributes.get("href", ""))
        if tag not in self._VOID_ELEMENTS:
            self._stack.append(tag)

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = {name: value or "" for name, value in attrs}
        if "id" in attributes:
            self.ids.append(attributes["id"])
        if tag in {"a", "link", "script", "img"}:
            attribute = "href" if tag in {"a", "link"} else "src"
            if attributes.get(attribute):
                self.references.append((attribute, attributes[attribute]))

    def handle_endtag(self, tag: str) -> None:
        if tag == "nav" and self._primary_nav_depth:
            self._primary_nav_depth -= 1
        if tag in self._VOID_ELEMENTS:
            return
        if not self._stack:
            self.nesting_errors.append(f"unexpected closing </{tag}>")
            return
        if self._stack[-1] == tag:
            self._stack.pop()
            return
        if tag in self._stack:
            self.nesting_errors.append(
                f"misnested </{tag}> after <{self._stack[-1]}>"
            )
            while self._stack and self._stack[-1] != tag:
                self._stack.pop()
            if self._stack:
                self._stack.pop()
            return
        self.nesting_errors.append(f"unexpected closing </{tag}>")

    def close(self) -> None:
        super().close()
        if self._stack:
            self.nesting_errors.append(
                "unclosed elements: " + ", ".join(self._stack[-8:])
            )


def _parse_site_html(path: Path) -> _SiteHTMLParser:
    parser = _SiteHTMLParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def _is_external_reference(value: str) -> bool:
    lowered = value.strip().lower()
    return lowered.startswith(
        ("http://", "https://", "mailto:", "tel:", "javascript:", "data:", "//")
    )


def validate_site(root: Path | str = REPO_ROOT) -> list[str]:
    """Return all structural, link, search-index, and content-presence errors."""
    root = Path(root).resolve()
    website_dir = root / "website"
    pages_dir = website_dir / "pages"
    errors: list[str] = []
    if not website_dir.exists():
        return [f"website directory does not exist: {website_dir}"]

    html_paths = sorted(website_dir.rglob("*.html"))
    if not html_paths:
        return ["website contains no HTML pages"]

    parsed_pages: dict[Path, _SiteHTMLParser] = {}
    expected_nav_targets = {target for _, _, target in NAV_ITEMS}
    for path in html_paths:
        parser = _parse_site_html(path)
        parsed_pages[path] = parser
        relative = path.relative_to(root).as_posix()
        for nesting_error in parser.nesting_errors:
            errors.append(f"{relative}: {nesting_error}")
        duplicate_ids = sorted(
            {
                value
                for value in parser.ids
                if parser.ids.count(value) > 1
            }
        )
        if duplicate_ids:
            errors.append(
                f"{relative}: duplicate id(s): {', '.join(duplicate_ids)}"
            )
        if path.parent == website_dir / "simulations":
            # Simulations are deliberately standalone: they are embedded in an
            # iframe and also opened in their own tab, so they carry their own
            # styling and do not repeat the site navigation.
            continue
        nav_hrefs = parser.primary_nav_hrefs
        missing_targets = sorted(
            target
            for target in expected_nav_targets
            if not any(href.endswith(target) for href in nav_hrefs)
        )
        if missing_targets:
            errors.append(
                f"{relative}: primary navigation is missing "
                f"{', '.join(missing_targets)}"
            )

    id_cache: dict[Path, set[str]] = {
        path: set(parser.ids) for path, parser in parsed_pages.items()
    }
    for path, parser in parsed_pages.items():
        relative = path.relative_to(root).as_posix()
        for attribute, value in parser.references:
            if _is_external_reference(value):
                continue
            split = urlsplit(value)
            if split.scheme or split.netloc:
                errors.append(
                    f"{relative}: unsupported internal URL in {attribute}: {value}"
                )
                continue
            decoded_path = unquote(split.path)
            if decoded_path.startswith("/"):
                errors.append(
                    f"{relative}: absolute site path is not portable: {value}"
                )
                continue
            if decoded_path:
                target = (path.parent / decoded_path).resolve()
                try:
                    target.relative_to(website_dir.resolve())
                    inside_website = True
                except ValueError:
                    inside_website = False
                if not inside_website:
                    # Intentional anchors outside the site tree (e.g. repo-root
                    # notebooks) are fine when the target actually exists; only
                    # genuinely missing targets are errors.
                    if not target.exists():
                        errors.append(
                            f"{relative}: link escapes the website directory: {value}"
                        )
                        continue
                elif not target.exists():
                    errors.append(
                        f"{relative}: broken {attribute} target {value}"
                    )
                    continue
            else:
                target = path.resolve()
            if split.fragment and target.suffix == ".html":
                target_parser = parsed_pages.get(target)
                if target_parser is None:
                    target_parser = _parse_site_html(target)
                    id_cache[target] = set(target_parser.ids)
                if unquote(split.fragment) not in id_cache[target]:
                    errors.append(
                        f"{relative}: missing fragment target {value}"
                    )

    for path in html_paths:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(root).as_posix()
        lowered = text.lower()
        if "file://" in lowered or "localhost" in lowered or "127.0.0.1" in lowered:
            errors.append(f"{relative}: contains a non-portable local URL")
        if re.search(r"(?:file://|/(?:home|users|var|opt|tmp)/)", lowered):
            errors.append(f"{relative}: contains an absolute filesystem path")

    exams, _ = load_exams(root / "content")
    topics, _ = load_topics(root / "content")
    pages_dir = website_dir / "pages"
    search_path = website_dir / "search-index.json"
    embedded_index_path = website_dir / "assets" / "js" / "search-index.js"
    search_records: list[dict[str, object]] = []
    if not search_path.exists():
        errors.append("website/search-index.json is missing")
    else:
        try:
            payload = json.loads(search_path.read_text(encoding="utf-8"))
            if isinstance(payload, list):
                search_records = [item for item in payload if isinstance(item, dict)]
            else:
                errors.append("website/search-index.json must contain a list")
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"website/search-index.json is invalid: {exc}")
    if not embedded_index_path.exists():
        errors.append("website/assets/js/search-index.js is missing")

    search_ids = {str(record.get("id")) for record in search_records}
    for exam in exams:
        exam_path = pages_dir / f"exam-{exam.exam_id}.html"
        if not exam_path.exists():
            errors.append(f"missing exam page: {exam_path.name}")
            continue
        exam_text = exam_path.read_text(encoding="utf-8")
        for question in exam.questions:
            if question.id not in search_ids:
                errors.append(
                    f"{question.id}: missing from the generated search index"
                )
            marker = (
                f'<article class="question" id="{html.escape(question.id, quote=True)}"'
            )
            if marker not in exam_text:
                errors.append(f"{question.id}: missing id anchor on {exam_path.name}")
                continue
            start = exam_text.find(marker)
            end = exam_text.find("</article>", start)
            article = exam_text[start:end] if end != -1 else exam_text[start:]
            if "question-statement" not in article:
                errors.append(f"{question.id}: rendered statement is missing")
            if "correct-answer" not in article:
                errors.append(f"{question.id}: rendered correct answer is missing")
            answer_match = re.search(
                r'<p class="correct-answer">(.*?)</p>', article, re.DOTALL
            )
            if answer_match and "missing-content" in answer_match.group(1):
                errors.append(f"{question.id}: correct answer is not available")
            if "solution-steps" not in article:
                errors.append(f"{question.id}: rendered solution steps are missing")

    source_topics = [topic for topic in topics if not topic.is_placeholder]
    for topic in source_topics:
        if topic.slug not in search_ids:
            errors.append(f"{topic.slug}: missing from the generated search index")
    for slug in CONTROLLED_TOPICS:
        topic_path = pages_dir / f"topic-{slug}.html"
        if not topic_path.exists():
            errors.append(f"missing topic page: {topic_path.name}")

    complete_topic_set = len(source_topics) == len(CONTROLLED_TOPICS)
    if complete_topic_set:
        required_topic_sections = (
            "key facts",
            "formulas",
            "worked example",
            "calculator",
            "common exam traps",
        )
        for topic in source_topics:
            topic_text = (pages_dir / f"topic-{topic.slug}.html").read_text(
                encoding="utf-8"
            ).lower()
            missing_sections = [
                section
                for section in required_topic_sections
                if section not in topic_text
            ]
            if missing_sections:
                errors.append(
                    f"{topic.slug}: missing topic section(s): "
                    f"{', '.join(missing_sections)}"
                )

    key_topics = {str(item["topic"]) for item in KEY_POINTS}
    if key_topics != set(CONTROLLED_TOPICS):
        missing = sorted(set(CONTROLLED_TOPICS) - key_topics)
        extra = sorted(key_topics - set(CONTROLLED_TOPICS))
        if missing:
            errors.append(
                "key-point list is missing topic(s): " + ", ".join(missing)
            )
        if extra:
            errors.append(
                "key-point list contains unknown topic(s): " + ", ".join(extra)
            )
    key_points_path = root / "docs" / "key-points.md"
    if not key_points_path.exists():
        errors.append("docs/key-points.md is missing")
    else:
        key_text = key_points_path.read_text(encoding="utf-8").lower()
        # The hand-authored key-points.md is organised by course week (W01–W13)
        # rather than by topic slug with HTML links, so check that each controlled
        # topic title appears somewhere in the document (case-insensitive, with the
        # topic slug as a fallback for titles that are shortened in the source).
        for slug in CONTROLLED_TOPICS:
            topic_title = next(
                (str(item["title"]) for item in KEY_POINTS if str(item["topic"]) == slug),
                slug.replace("-", " "),
            )
            if topic_title.lower() not in key_text:
                if slug.replace("-", " ").lower() not in key_text:
                    errors.append(f"docs/key-points.md does not cover {slug}")

    calculator_path = website_dir / "calculators.html"
    if not calculator_path.exists():
        errors.append("website/calculators.html is missing")
    else:
        calculator_text = calculator_path.read_text(encoding="utf-8")
        listed_names = set(re.findall(r'id="calculator-([A-Za-z0-9_]+)"', calculator_text))
        source_details = source_function_details(root / "src" / "discrete_tools.py")
        for name in sorted(listed_names - set(source_details)):
            errors.append(
                f"calculators.html lists missing public function: {name}"
            )
    return errors


def _visible_text_for_latex_guard(html_text: str) -> str:
    """Return the visible text of an HTML document, minus markup and attribute values.

    The LaTeX guard must not flag LaTeX that only appears in accessibility
    attributes (aria-label, title, alt, data-*) or inside script/style/code
    blocks, since that content is not visible text. Strip those first, then
    return the remaining text for scanning.
    """
    # Drop script and style blocks entirely (their contents are not visible).
    text = re.sub(
        r"<(script|style)\b[^>]*>.*?</\1\s*>",
        "",
        html_text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    # Drop code blocks: code formatting is not mathematics.
    text = re.sub(
        r"<code\b[^>]*>.*?</code\s*>",
        "",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    # Strip attribute values so LaTeX living only in aria-label / title / alt /
    # data-* attributes is not scanned as visible text.
    text = re.sub(
        r"\s(?:aria-label|title|alt|data-[\w.-]+)=\"[^\"]*\"",
        "",
        text,
    )
    text = re.sub(
        r"\s(?:aria-label|title|alt|data-[\w.-]+)='[^']*'",
        "",
        text,
    )
    # Remove every remaining tag; what is left is visible text plus entities.
    text = re.sub(r"<[^>]+>", " ", text)
    return html.unescape(text)


# Build-time LaTeX guard: raw LaTeX commands must never leak into the visible
# text of the generated HTML. Every math span is rendered to Unicode/HTML by the
# offline pipeline, so any remaining command marker in visible text is a defect.
# These are reported as warnings (printed, non-fatal) so the build does not fail
# on legacy content that still carries raw command markers.
RAW_LATEX_PATTERNS = (
    (r"\\frac", r"\\frac{...}"),
    (r"\\binom", r"\\binom{n}{k}"),
    (r"\\rightarrow", r"\\rightarrow"),
    (r"\\sum", r"\\sum"),
    (r"\\forall", r"\\forall"),
    (r"\\exists", r"\\exists"),
    (r"\\le", r"\\le"),
    (r"\\ge", r"\\ge"),
    (r"\\odot", r"\\odot"),
    (r"\\land", r"\\land"),
    (r"\\lor", r"\\lor"),
    (r"\$\$", "$$"),
)


def _latex_guard_warnings(html_paths: Iterable[Path], root: Path) -> list[str]:
    """Scan every page's visible text for raw LaTeX leaks."""
    latex_warnings: list[str] = []
    for path in html_paths:
        text = path.read_text(encoding="utf-8")
        visible = _visible_text_for_latex_guard(text)
        relative = path.relative_to(root).as_posix()
        for line_number, line in enumerate(visible.splitlines(), start=1):
            for pattern, label in RAW_LATEX_PATTERNS:
                if re.search(pattern, line):
                    latex_warnings.append(
                        f"{relative}:{line_number}: raw LaTeX {label} leaked into HTML"
                    )
            if "$" in line:
                latex_warnings.append(
                    f"{relative}:{line_number}: unmatched $ leaked into HTML"
                )
    return latex_warnings


def main(argv: Sequence[str] | None = None) -> int:
    """Command-line entry point."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    root = Path(arguments[0]).resolve() if arguments else REPO_ROOT
    summary = build_site(root)
    print(
        f"Built {summary.exams} exam pages, {summary.topics} topic guides, "
        f"{summary.questions} questions, and {summary.search_records} search records."
    )
    for warning in summary.warnings:
        print(f"Warning: {warning}", file=sys.stderr)
    errors = validate_site(root)
    html_paths = sorted((root / "website").rglob("*.html"))
    latex_warnings = _latex_guard_warnings(html_paths, root)
    for warning in latex_warnings:
        print(f"Warning: {warning}", file=sys.stderr)
    if errors:
        print(f"Validation found {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Site validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

