import math
import re
from collections.abc import Callable, Iterable, Sequence
from functools import cache
from itertools import combinations, permutations, product

import sympy as sp
from sympy import Poly, symbols
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


# Private helper: silent extended Euclidean algorithm.
# Returns (gcd, s, t) such that gcd = s*a + t*b.
def _min_gcd_congruences(a, b):
    rlist = [a, b]
    qlist = []
    while True:
        r1 = rlist[-2]
        r2 = rlist[-1]
        if r2 == 0:
            break
        new_r = r1 % r2
        qlist.append(r1 // r2)
        rlist.append(new_r)
    slist = [1, 0]
    tlist = [0, 1]
    for q in qlist:
        slist.append(slist[-2] - q * slist[-1])
        tlist.append(tlist[-2] - q * tlist[-1])
    return rlist[-2], slist[-2], tlist[-2]


# Solves a system of congruences x ≡ a_i (mod n_i) using CRT.
# Input: list of [a, n] pairs, e.g. [[1, 2], [1, 5], [7, 9]]
# Requires pairwise coprime moduli.
def congruences_system_solver(system):
    m = 1
    for cong in system:
        m *= cong[1]
    M_list = []
    for cong in system:
        M_list.append(m // cong[1])
    y_list = []
    for i in range(len(M_list)):
        r, s, t = _min_gcd_congruences(M_list[i], system[i][1])
        y_list.append(s)
    x = 0
    for i in range(len(M_list)):
        x += system[i][0] * M_list[i] * y_list[i]
    x = x % m
    print(f"{{{x} + {m}k | k ∈ ℤ}}")
    return x, m


def polynomial_gcd(poly1, poly2, show_steps=False):
    p1 = Poly(poly1)
    p2 = Poly(poly2, *p1.gens)
    g = sp.gcd(p1, p2).monic()
    if show_steps:
        print(f"gcd({p1.as_expr()}, {p2.as_expr()}) = {g.as_expr()}")
    return g


def polynomial_extended_gcd(poly1, poly2, show_steps=False):
    p1 = Poly(poly1)
    p2 = Poly(poly2, *p1.gens)
    s, t, g = sp.gcdex(p1, p2)
    s, t, g = Poly(s, *p1.gens), Poly(t, *p1.gens), Poly(g, *p1.gens)
    lc = g.LC()
    if lc != 1:
        g = g.monic()
        s = Poly(s.as_expr() / lc, *p1.gens)
        t = Poly(t.as_expr() / lc, *p1.gens)
    if show_steps:
        print(f"gcd = {g.as_expr()}")
        print(
            f"Bezout: ({s.as_expr()})*({p1.as_expr()}) + ({t.as_expr()})*({p2.as_expr()})"
        )
    return g, s, t


def recursive_piecewise_value(
    n: int,
    initial_values: dict[int, int],
    even_rule: Callable[[int, Callable[[int], int]], int],
    odd_rule: Callable[[int, Callable[[int], int]], int],
):
    if n < 0:
        raise ValueError("n must be non-negative.")
    missing_base = [
        k
        for k in range(min(initial_values), max(initial_values) + 1)
        if k not in initial_values
    ]
    if missing_base:
        raise ValueError(f"Base values are not contiguous. Missing: {missing_base}")

    @cache
    def a(k: int) -> int:
        if k in initial_values:
            return initial_values[k]
        if k % 2 == 0:
            return even_rule(k, a)
        return odd_rule(k, a)

    return a(n)


def subset_count_size(n: int, k: int) -> int:
    return math.comb(n, k)


def subset_parity_counts_1_to_n(n: int) -> dict[str, int]:
    evens = n // 2
    odds = n - evens

    odd_even_and_even_odd = (
        0 if evens == 0 or odds == 0 else (2 ** (evens - 1)) * (2 ** (odds - 1))
    )
    odd_odd_and_even_even = (
        0 if odds == 0 or evens == 0 else (2 ** (odds - 1)) * (2 ** (evens - 1))
    )
    odd_odd = 0 if odds == 0 else (2**evens) * (2 ** (odds - 1))

    return {
        "odd_even_and_even_odd": odd_even_and_even_odd,
        "odd_odd_and_even_even": odd_odd_and_even_even,
        "odd_odd": odd_odd,
    }


def match_answers(correct_value, options: Sequence[str]) -> list[str]:
    p, q = symbols("p q")
    matched = []
    for option in options:
        if option.strip().lower() == "none of these":
            continue
        try:
            if sp.simplify(sp.sympify(option) - correct_value) == 0:
                matched.append(option)
        except Exception:
            continue
    if not matched and any(opt.strip().lower() == "none of these" for opt in options):
        return ["None of these"]
    return matched


def classify_function_finite(
    domain: Iterable, codomain: Iterable, func: Callable
) -> dict[str, object]:
    domain = list(domain)
    codomain = list(codomain)

    images = {}
    for x in domain:
        y = func(x)
        images[x] = y
        if y not in codomain:
            return {
                "well_defined": False,
                "injective": None,
                "surjective": None,
                "classification": "not well defined",
                "counterexample": (x, y),
            }

    values = list(images.values())
    injective = len(set(values)) == len(values)
    surjective = set(values) == set(codomain)

    if injective and surjective:
        cls = "Both surjective and injective"
    elif injective:
        cls = "Injective but not surjective"
    elif surjective:
        cls = "Surjective but not injective"
    else:
        cls = "Well defined but neither surjective nor injective"

    return {
        "well_defined": True,
        "injective": injective,
        "surjective": surjective,
        "classification": cls,
        "mapping": images,
    }


def _normalize_number_set_name(name: str) -> str:
    name = (
        name.strip()
        .replace("ℕ", "N")
        .replace("ℤ", "Z")
        .replace("ℚ", "Q")
        .replace("ℝ", "R")
    )
    name = name.upper()
    aliases = {"NN": "N", "ZZ": "Z", "QQ": "Q", "RR": "R"}
    return aliases.get(name, name)


def classify_linear_function_descriptor(descriptor: str) -> dict[str, object]:
    pattern = re.compile(
        r"f\s*:\s*([A-Za-zℕℤℚℝ]+)\s*[-–>]+\s*([A-Za-zℕℤℚℝ]+).*?f\s*\(\s*x\s*\)\s*=\s*(.+)$",
        re.IGNORECASE,
    )
    m = pattern.search(descriptor.strip())
    if not m:
        raise ValueError(
            "Could not parse descriptor. Use format like: f: NN -> NN, f(x)=2x+7"
        )

    domain = _normalize_number_set_name(m.group(1))
    codomain = _normalize_number_set_name(m.group(2))
    expr_str = m.group(3).replace("^", "**")
    x = symbols("x")
    transformations = standard_transformations + (implicit_multiplication_application,)
    expr = parse_expr(expr_str, local_dict={"x": x}, transformations=transformations)
    linear = sp.Poly(sp.expand(expr), x)
    if linear.degree() > 1:
        raise ValueError(
            "This helper currently supports linear functions only: f(x)=ax+b"
        )

    a = sp.simplify(linear.coeffs()[0] if linear.degree() == 1 else 0)
    b = sp.simplify(linear.nth(0))
    a_int = bool(a.is_integer)
    b_int = bool(b.is_integer)

    well_defined = True
    if domain == "N" and codomain == "N":
        well_defined = a_int and b_int and a >= 0 and b >= 0
    elif domain == "N" and codomain in ("Z",) or domain == "Z" and codomain in ("Z",):
        well_defined = a_int and b_int
    elif domain == "Z" and codomain == "N":
        well_defined = a == 0 and b_int and b >= 0
    elif domain == "R" and codomain == "Z":
        well_defined = a == 0 and b_int
    elif domain == "R" and codomain == "Q":
        well_defined = a == 0 and b.is_rational
    elif domain in ("R", "Q") and codomain in ("R", "Q"):
        well_defined = True

    if not well_defined:
        return {
            "well_defined": False,
            "injective": None,
            "surjective": None,
            "classification": "not well defined",
            "domain": domain,
            "codomain": codomain,
            "expression": sp.expand(expr),
        }

    injective = bool(a != 0)
    if domain == "N" and codomain == "N":
        surjective = bool(a == 1 and b == 0)
    elif domain == "Z" and codomain == "Z":
        surjective = bool(abs(a) == 1)
    elif domain == "R" and codomain == "R" or domain == "Q" and codomain == "Q":
        surjective = bool(a != 0)
    else:
        surjective = False

    if injective and surjective:
        cls = "Both surjective and injective"
    elif injective:
        cls = "Injective but not surjective"
    elif surjective:
        cls = "Surjective but not injective"
    else:
        cls = "Well defined but neither surjective nor injective"

    return {
        "well_defined": True,
        "injective": injective,
        "surjective": surjective,
        "classification": cls,
        "domain": domain,
        "codomain": codomain,
        "expression": sp.expand(expr),
    }


class _LogicParser:
    _token_pattern = re.compile(
        r"\s*(<=>|↔|=>|->|→|\(|\)|¬|!|not\b|and\b|or\b|∧|∨|[A-Za-z_][A-Za-z0-9_]*)"
    )

    def __init__(self, expression: str):
        self.tokens = self._tokenize(expression)
        self.pos = 0

    def _tokenize(self, expression: str):
        tokens = []
        i = 0
        while i < len(expression):
            m = self._token_pattern.match(expression, i)
            if not m:
                raise ValueError(f"Invalid token near: {expression[i : i + 15]}")
            token = m.group(1)
            if token and not token.isspace():
                tokens.append(token)
            i = m.end()
        return tokens

    def _peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def _eat(self, token=None):
        cur = self._peek()
        if cur is None:
            return None
        if token is not None and cur != token:
            raise ValueError(f"Expected {token}, got {cur}")
        self.pos += 1
        return cur

    def parse(self):
        node = self._parse_equiv()
        if self._peek() is not None:
            raise ValueError(f"Unexpected token: {self._peek()}")
        return node

    def _parse_equiv(self):
        node = self._parse_impl()
        while self._peek() in ("<=>", "↔"):
            op = self._eat()
            rhs = self._parse_impl()
            node = (op, node, rhs)
        return node

    def _parse_impl(self):
        node = self._parse_or()
        if self._peek() in ("=>", "->", "→"):
            op = self._eat()
            rhs = self._parse_impl()
            return (op, node, rhs)
        return node

    def _parse_or(self):
        node = self._parse_and()
        while self._peek() in ("or", "∨"):
            op = self._eat()
            rhs = self._parse_and()
            node = (op, node, rhs)
        return node

    def _parse_and(self):
        node = self._parse_not()
        while self._peek() in ("and", "∧"):
            op = self._eat()
            rhs = self._parse_not()
            node = (op, node, rhs)
        return node

    def _parse_not(self):
        if self._peek() in ("not", "¬", "!"):
            op = self._eat()
            return (op, self._parse_not())
        return self._parse_primary()

    def _parse_primary(self):
        token = self._peek()
        if token == "(":
            self._eat("(")
            node = self._parse_equiv()
            self._eat(")")
            return node
        if token is None:
            raise ValueError("Unexpected end of expression.")
        if re.match(r"[A-Za-z_][A-Za-z0-9_]*$", token):
            self._eat()
            return ("var", token)
        raise ValueError(f"Unexpected token: {token}")


def _logic_variables(ast_node) -> set[str]:
    if ast_node[0] == "var":
        return {ast_node[1]}
    if ast_node[0] in ("not", "¬", "!"):
        return _logic_variables(ast_node[1])
    if len(ast_node) == 3:
        return _logic_variables(ast_node[1]) | _logic_variables(ast_node[2])
    return set()


def _logic_eval(ast_node, valuation: dict[str, bool]) -> bool:
    op = ast_node[0]
    if op == "var":
        return valuation[ast_node[1]]
    if op in ("not", "¬", "!"):
        return not _logic_eval(ast_node[1], valuation)
    if op in ("and", "∧"):
        return _logic_eval(ast_node[1], valuation) and _logic_eval(
            ast_node[2], valuation
        )
    if op in ("or", "∨"):
        return _logic_eval(ast_node[1], valuation) or _logic_eval(
            ast_node[2], valuation
        )
    if op in ("=>", "->", "→"):
        return (not _logic_eval(ast_node[1], valuation)) or _logic_eval(
            ast_node[2], valuation
        )
    if op in ("<=>", "↔"):
        return _logic_eval(ast_node[1], valuation) == _logic_eval(
            ast_node[2], valuation
        )
    raise ValueError(f"Unknown operator: {op}")


def tautology_checker(expression: str) -> dict[str, object]:
    parser = _LogicParser(expression)
    ast = parser.parse()
    vars_sorted = sorted(_logic_variables(ast))

    table = []
    all_true = True
    for values in product([False, True], repeat=len(vars_sorted)):
        valuation = dict(zip(vars_sorted, values, strict=True))
        result = _logic_eval(ast, valuation)
        table.append({"valuation": valuation, "result": result})
        if not result:
            all_true = False

    return {
        "variables": vars_sorted,
        "is_tautology": all_true,
        "truth_table": table,
    }


def get_permutations(items: str | Sequence[str]) -> list[str]:
    return ["".join(p) for p in permutations(items)]


# ---------------------------------------------------------------------------
# Derangements
# ---------------------------------------------------------------------------


def derangements_count(n: int) -> int:
    """D(n): number of derangements of n elements. D(n) = n! * Σ (-1)^k/k! for k=0..n"""
    return round(
        math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1))
    )


def get_derangements(items: str | Sequence[str]) -> list[str]:
    """All permutations of items where no element stays in its original position."""
    items = list(items)
    return [
        "".join(p)
        for p in permutations(items)
        if all(p[i] != items[i] for i in range(len(items)))
    ]


# ---------------------------------------------------------------------------
# N-cubes (hypercube graphs Q_n)
# ---------------------------------------------------------------------------


def hypercube_vertices(n: int) -> list[str]:
    """Vertices of Q_n: all binary strings of length n."""
    return ["".join(str(b) for b in bits) for bits in product([0, 1], repeat=n)]


def hypercube_edges(n: int) -> list[tuple[str, str]]:
    """Edges of Q_n: pairs of binary strings differing in exactly one bit."""
    verts = hypercube_vertices(n)
    return [
        (u, v)
        for i, u in enumerate(verts)
        for v in verts[i + 1 :]
        if sum(a != b for a, b in zip(u, v, strict=True)) == 1
    ]


def hypercube_info(n: int) -> dict[str, object]:
    """Stats about Q_n: vertex count, edge count, degree, Hamilton cycle existence."""
    verts = hypercube_vertices(n)
    edges = hypercube_edges(n)
    return {
        "n": n,
        "vertices": 2**n,
        "edges": n * 2 ** (n - 1),
        "degree": n,  # every vertex has degree n (n-regular)
        "bipartite": True,  # Q_n is always bipartite
        "hamiltonian": n >= 1,  # Q_n has a Hamilton cycle for n >= 1 (Gray code)
        "vertex_list": verts,
        "edge_count_check": len(edges) == n * 2 ** (n - 1),
    }


def divide_with_remainder(a: int, b: int) -> tuple[int, int]:
    """Returns (quotient, remainder) for a ÷ b and prints a human-readable line."""
    q, r = divmod(a, b)
    print(f"{a} = {q}·{b} + {r}   (remainder {r})")
    return q, r


def get_r_permutations(items: str | Sequence[str], r: int) -> list[str]:
    """All r-permutations of items (order matters, no repetition)."""
    return ["".join(p) for p in permutations(items, r)]


def get_combinations(items: str | Sequence[str]) -> list[str]:
    """All non-empty subsets of items (all sizes, order does not matter)."""
    result = []
    for r in range(1, len(items) + 1):
        result.extend("".join(c) for c in combinations(items, r))
    return result


def get_r_combinations(items: str | Sequence[str], r: int) -> list[str]:
    """All r-combinations of items (order does not matter)."""
    return ["".join(c) for c in combinations(items, r)]


def minimum_selections_for_sum(numbers: Sequence[int], target_sum: int) -> int | None:
    """
     Minimum items to draw (worst case) to guarantee a pair summing to target_sum.
    Returns None if no such pair exists in numbers.
    Pigeonhole: worst case = draw all singletons + 1 from each pair + 1 more.
    """
    num_set = set(numbers)
    can_pair = {
        a for a in numbers if (target_sum - a) in num_set and a != target_sum - a
    }
    if not can_pair:
        return None
    num_pairs = len(can_pair) // 2
    safe = [x for x in numbers if x not in can_pair]
    return len(safe) + num_pairs + 1


def count_permutations_subsequence(items: str | Sequence[str], subsequence: str) -> int:
    """Count permutations containing `subsequence` as a (non-contiguous) subsequence."""

    def has_subseq(perm: str, sub: str) -> bool:
        it = iter(perm)
        return all(c in it for c in sub)

    return sum(1 for p in get_permutations(items) if has_subseq(p, subsequence))


def count_permutations_with_constraints(
    items: str | Sequence[str],
    must_contain_any: Sequence[str] | None = None,
    must_contain_all: Sequence[str] | None = None,
    must_not_contain_any: Sequence[str] | None = None,
    exactly_one_of: Sequence[str] | None = None,
) -> int:
    perms = get_permutations(items)
    count = 0
    for perm in perms:
        if must_contain_any and not any(pat in perm for pat in must_contain_any):
            continue
        if must_contain_all and not all(pat in perm for pat in must_contain_all):
            continue
        if must_not_contain_any and any(pat in perm for pat in must_not_contain_any):
            continue
        if exactly_one_of and sum(1 for pat in exactly_one_of if pat in perm) != 1:
            continue
        count += 1
    return count


class _SetExprParser:
    _tok = re.compile(
        r"\s*(\(|\)|~|\\|∪|∩|union\b|inter\b|without\b|overline\b|[A-Za-z_][A-Za-z0-9_]*)"
    )

    def __init__(self, expression: str):
        self.tokens = self._tokenize(expression)
        self.pos = 0

    def _tokenize(self, expression: str):
        tokens = []
        i = 0
        while i < len(expression):
            m = self._tok.match(expression, i)
            if not m:
                raise ValueError(f"Invalid set token near: {expression[i : i + 15]}")
            tokens.append(m.group(1))
            i = m.end()
        return tokens

    def _peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def _eat(self, expected=None):
        token = self._peek()
        if token is None:
            return None
        if expected and token != expected:
            raise ValueError(f"Expected {expected}, got {token}")
        self.pos += 1
        return token

    def parse(self):
        node = self._parse_union()
        if self._peek() is not None:
            raise ValueError(f"Unexpected token: {self._peek()}")
        return node

    def _parse_union(self):
        node = self._parse_inter()
        while self._peek() in ("union", "∪"):
            op = self._eat()
            rhs = self._parse_inter()
            node = (op, node, rhs)
        return node

    def _parse_inter(self):
        node = self._parse_unary()
        while self._peek() in ("inter", "∩", "without", "\\"):
            op = self._eat()
            rhs = self._parse_unary()
            node = (op, node, rhs)
        return node

    def _parse_unary(self):
        if self._peek() in ("~", "overline"):
            op = self._eat()
            return (op, self._parse_unary())
        return self._parse_primary()

    def _parse_primary(self):
        token = self._peek()
        if token == "(":
            self._eat("(")
            node = self._parse_union()
            self._eat(")")
            return node
        if token is None:
            raise ValueError("Unexpected end of set expression.")
        if re.match(r"[A-Za-z_][A-Za-z0-9_]*$", token):
            self._eat()
            return ("var", token)
        raise ValueError(f"Unexpected token: {token}")


def _set_eval(ast_node, sets: dict[str, set], universal_set: set):
    op = ast_node[0]
    if op == "var":
        if ast_node[1] not in sets:
            raise KeyError(f"Unknown set name: {ast_node[1]}")
        return set(sets[ast_node[1]])
    if op in ("~", "overline"):
        return set(universal_set) - _set_eval(ast_node[1], sets, universal_set)
    if op in ("union", "∪"):
        return _set_eval(ast_node[1], sets, universal_set) | _set_eval(
            ast_node[2], sets, universal_set
        )
    if op in ("inter", "∩"):
        return _set_eval(ast_node[1], sets, universal_set) & _set_eval(
            ast_node[2], sets, universal_set
        )
    if op in ("without", "\\"):
        return _set_eval(ast_node[1], sets, universal_set) - _set_eval(
            ast_node[2], sets, universal_set
        )
    raise ValueError(f"Unknown set op: {op}")


def evaluate_set_expression(
    expression: str, sets: dict[str, set], universal_set: set
) -> set:
    ast = _SetExprParser(expression).parse()
    return _set_eval(ast, sets, set(universal_set))


def find_equivalent_set_options(
    target_expression: str,
    option_expressions: Sequence[str],
    sets: dict[str, set],
    universal_set: set,
) -> list[str]:
    target = evaluate_set_expression(target_expression, sets, universal_set)
    return [
        option
        for option in option_expressions
        if evaluate_set_expression(option, sets, universal_set) == target
    ]


def seating_count_two_tables(n: int, distinguish_left_right=False) -> int:
    if n <= 0:
        raise ValueError("n must be positive.")
    numerator = math.factorial(3 * n)
    denominator = 2 * n * n if distinguish_left_right else 8 * n * n
    return sp.Rational(numerator, denominator)


def totient_prime_product(p: int, q: int) -> int:
    if not sp.isprime(p) or not sp.isprime(q) or not (p < q):
        raise ValueError("Require primes p < q.")
    return (p - 1) * (q - 1)


def check_totient_options(option_expressions: Sequence[str]) -> dict[str, bool]:
    p, q = symbols("p q")
    target = p * q - p - q + 1
    out = {}
    for expr in option_expressions:
        out[expr] = sp.simplify(sp.sympify(expr) - target) == 0
    return out


def coefficient_of_monomial(expression, powers: dict[str, int]) -> sp.Expr:
    powers = {str(k): v for k, v in powers.items()}
    symbol_names = sorted(powers.keys())
    syms = symbols(" ".join(symbol_names))
    if not isinstance(syms, tuple):
        syms = (syms,)
    poly = Poly(sp.expand(expression), *syms)
    monom = tuple(powers[name] for name in symbol_names)
    return poly.coeff_monomial(monom)


def coefficient_matches_options(
    expression, powers: dict[str, int], options: Sequence[str]
) -> list[str]:
    coeff = coefficient_of_monomial(expression, powers)
    matches = []
    for option in options:
        try:
            if sp.simplify(sp.sympify(option) - coeff) == 0:
                matches.append(option)
        except Exception:
            continue
    return matches


def empty_set_option_truths() -> dict[str, bool]:
    empty = frozenset()
    option_set_with_empty = {empty}
    option_builder_empty = {x for x in []}
    option_set_with_set_with_empty = {frozenset({empty})}

    return {
        "{∅}": empty in option_set_with_empty,
        "{x ∈ ℝ : x < x}": empty in option_builder_empty,
        "{{∅}}": empty in option_set_with_set_with_empty,
        "∅": empty in set(),
    }


PolynomialGCD = polynomial_gcd
PolynomialExtendedGCD = polynomial_extended_gcd


# ---------------------------------------------------------------------------
# Number Theory basics
# ---------------------------------------------------------------------------


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def primes_below(n: int) -> list[int]:
    return [i for i in range(2, n) if is_prime(i)]


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b)


def extended_euclidean_table(a: int, b: int):
    """
    Extended Euclidean algorithm for integers, displayed as a readable table.

    Columns:
      step      — iteration index
      quotient  — floor(r_{k-2} / r_{k-1}), blank for first two rows
      remainder — current remainder r_k  (last non-zero = GCD)
      s (coeff of a)  — Bézout coefficient: remainder = s*a + t*b
      t (coeff of b)

    The GCD is the last non-zero value in the 'remainder' column.
    Prints: gcd(a, b) = result = s*a + t*b
    """
    import polars as pl

    r_prev, s_prev, t_prev = a, 1, 0
    r_curr, s_curr, t_curr = b, 0, 1
    rows = [
        {
            "step": 0,
            "quotient": None,
            "remainder": r_prev,
            f"s (×{a})": s_prev,
            f"t (×{b})": t_prev,
        },
        {
            "step": 1,
            "quotient": None,
            "remainder": r_curr,
            f"s (×{a})": s_curr,
            f"t (×{b})": t_curr,
        },
    ]
    k = 1
    while r_curr != 0:
        q = r_prev // r_curr
        r_next = r_prev % r_curr
        s_next = s_prev - q * s_curr
        t_next = t_prev - q * t_curr
        k += 1
        rows.append(
            {
                "step": k,
                "quotient": q,
                "remainder": r_next,
                f"s (×{a})": None if r_next == 0 else s_next,
                f"t (×{b})": None if r_next == 0 else t_next,
            }
        )
        r_prev, s_prev, t_prev = r_curr, s_curr, t_curr
        r_curr, s_curr, t_curr = r_next, s_next, t_next

    gcd_val, s_coeff, t_coeff = r_prev, s_prev, t_prev
    print(f"  gcd({a}, {b}) = {gcd_val}")
    print(f"  Bézout: {gcd_val} = ({s_coeff})·{a} + ({t_coeff})·{b}")
    print("  ↑ last non-zero in 'remainder' column")
    return pl.DataFrame(rows)


def polynomial_extended_euclidean_table(poly1, poly2):
    """
    Extended Euclidean algorithm for polynomials, displayed as a readable table.

    Columns:
      step      — iteration index
      quotient  — polynomial quotient at this step, blank for first two rows
      remainder — current remainder polynomial  (last non-zero = monic GCD)
      s (coeff of f)  — Bézout coefficient
      t (coeff of g)

    The GCD is the last non-zero value in the 'remainder' column (made monic).
    Prints: gcd = ..., Bézout identity.
    """
    import polars as pl
    from sympy import Poly, div

    p1 = Poly(poly1).set_domain("QQ")
    p2 = Poly(poly2, *p1.gens).set_domain("QQ")
    f_label = str(p1.as_expr())
    g_label = str(p2.as_expr())

    r_prev, s_prev, t_prev = (
        p1,
        Poly(1, *p1.gens, domain="QQ"),
        Poly(0, *p1.gens, domain="QQ"),
    )
    r_curr, s_curr, t_curr = (
        p2,
        Poly(0, *p1.gens, domain="QQ"),
        Poly(1, *p1.gens, domain="QQ"),
    )

    rows = [
        {
            "step": 0,
            "quotient": None,
            "remainder": str(r_prev.as_expr()),
            "s (×f)": str(s_prev.as_expr()),
            "t (×g)": str(t_prev.as_expr()),
        },
        {
            "step": 1,
            "quotient": None,
            "remainder": str(r_curr.as_expr()),
            "s (×f)": str(s_curr.as_expr()),
            "t (×g)": str(t_curr.as_expr()),
        },
    ]
    k = 1
    while not r_curr.is_zero:
        q, r_next = div(r_prev, r_curr, *p1.gens, domain="QQ")
        q = Poly(q, *p1.gens, domain="QQ")
        r_next = Poly(r_next, *p1.gens, domain="QQ")
        s_next = s_prev - q * s_curr
        t_next = t_prev - q * t_curr
        k += 1
        rows.append(
            {
                "step": k,
                "quotient": str(q.as_expr()),
                "remainder": str(r_next.as_expr()),
                "s (×f)": None if r_next.is_zero else str(s_next.as_expr()),
                "t (×g)": None if r_next.is_zero else str(t_next.as_expr()),
            }
        )
        r_prev, s_prev, t_prev = r_curr, s_curr, t_curr
        r_curr, s_curr, t_curr = r_next, s_next, t_next

    gcd_poly = r_prev.monic()
    lc = r_prev.LC()
    s_monic = Poly(s_prev.as_expr() / lc, *p1.gens, domain="QQ")
    t_monic = Poly(t_prev.as_expr() / lc, *p1.gens, domain="QQ")
    print(f"  gcd = {gcd_poly.as_expr()}")
    print(
        f"  Bézout: ({s_monic.as_expr()})·({f_label}) + ({t_monic.as_expr()})·({g_label})"
    )
    print("  ↑ last non-zero in 'remainder' column (made monic)")
    return pl.DataFrame(rows)


# ---------------------------------------------------------------------------
# Relations
# ---------------------------------------------------------------------------


def is_reflexive(S: set, R: set) -> bool:
    return all((x, x) in R for x in S)


def is_irreflexive(S: set, R: set) -> bool:
    return not any((x, x) in R for x in S)


def is_symmetric(R: set) -> bool:
    return all((b, a) in R for a, b in R)


def is_antisymmetric(R: set) -> bool:
    return all((b, a) not in R for a, b in R if a != b)


def is_transitive(R: set) -> bool:
    return all((a, d) in R for a, b in R for c, d in R if b == c)


def is_equivalence_relation(S: set, R: set) -> bool:
    return is_reflexive(S, R) and is_symmetric(R) and is_transitive(R)


def is_partial_order(S: set, R: set) -> bool:
    return is_reflexive(S, R) and is_antisymmetric(R) and is_transitive(R)


def is_total_order(S: set, R: set) -> bool:
    if not is_partial_order(S, R):
        return False
    return all((a, b) in R or (b, a) in R for a in S for b in S)


def is_well_order(S: set, R: set) -> bool:
    """Finite total order is always a well order."""
    return is_total_order(S, R)


def is_covering_relation(S: set, R: set) -> bool:
    """Hasse diagram edges: irreflexive + antisymmetric, and transitive closure gives a partial order."""
    if not is_irreflexive(S, R):
        return False
    if not is_antisymmetric(R):
        return False
    # Build transitive closure and check it forms a strict partial order
    tc = set(R)
    for _ in range(len(S)):
        tc = tc | {(a, c) for a, b in tc for x, c in tc if b == x}
    # tc should be irreflexive (no cycles) and antisymmetric
    return is_irreflexive(S, tc) and is_antisymmetric(tc)


def classify_relation(S: set, R: set) -> dict[str, object]:
    refl = is_reflexive(S, R)
    irrefl = is_irreflexive(S, R)
    sym = is_symmetric(R)
    antisym = is_antisymmetric(R)
    trans = is_transitive(R)

    equiv = refl and sym and trans
    partial = refl and antisym and trans
    total = partial and all((a, b) in R or (b, a) in R for a in S for b in S)
    well = total  # finite sets: every total order is a well order

    # Hasse / covering edges: irreflexive, acyclic (its transitive closure is a
    # strict partial order) and minimal - no pair (x, z) in R is implied by a
    # two-step chain x R y and y R z. A non-reflexive relation is never a
    # partial/total order, so this branch is mutually exclusive with those.
    tc = set(R)
    for _ in range(len(S)):
        tc = tc | {(a, c) for a, b in tc for x, c in tc if b == x}
    covering = (
        irrefl
        and is_irreflexive(S, tc)
        and not any(
            (x, z) in R
            for x, y in R
            for y2, z in R
            if y == y2
        )
    )

    labels = []
    if covering:
        labels.append("Hasse / covering relation")
    if well:
        labels.append("Well order")
    elif total:
        labels.append("Total order")
    elif partial:
        labels.append("Partial order")
    if equiv:
        labels.append("Equivalence relation")
    if not labels:
        labels.append("None of the above")

    return {
        "reflexive": refl,
        "irreflexive": irrefl,
        "symmetric": sym,
        "antisymmetric": antisym,
        "transitive": trans,
        "classification": labels,
    }


# ---------------------------------------------------------------------------
# Bipartite graphs
# ---------------------------------------------------------------------------


def _gale_ryser(d1: list[int], d2: list[int]) -> bool:
    """True if a simple bipartite graph with degree sequences d1 (|V1|) and d2 (|V2|) exists."""
    if sum(d1) != sum(d2):
        return False
    d1 = sorted(d1, reverse=True)
    d2 = sorted(d2, reverse=True)
    n2 = len(d2)
    for k in range(1, len(d1) + 1):
        lhs = sum(d1[:k])
        rhs = sum(min(d2[j], k) for j in range(n2))
        if lhs > rhs:
            return False
    return True


def bipartite_degree_check(
    v1_degrees: list[int], v2_degrees: list[int]
) -> dict[str, object]:
    """
    Classify whether a bipartite graph with the given degree sequences exists.
    Returns classification string matching the exam answer options.
    """
    n1, n2 = len(v1_degrees), len(v2_degrees)
    s1, s2 = sum(v1_degrees), sum(v2_degrees)

    # Check bounds for simple graph
    v1_exceeds = any(d > n2 for d in v1_degrees)
    v2_exceeds = any(d > n1 for d in v2_degrees)

    simple_possible = (s1 == s2) and not v1_exceeds and not v2_exceeds
    if simple_possible:
        simple_possible = _gale_ryser(v1_degrees, v2_degrees)

    multi_possible = s1 == s2  # with multi-edges any equal-sum sequence works

    if simple_possible:
        classification = "Exists without multiple edges"
    elif multi_possible:
        classification = "Exists only with multiple edges"
    elif s1 < s2:
        classification = "Does not exist, but will if we increase a degree in V1"
    elif s1 > s2:
        classification = "Does not exist, but will if we increase a degree in V2"
    else:
        classification = "None of these"

    return {
        "sum_V1": s1,
        "sum_V2": s2,
        "v1_degree_exceeds_V2": v1_exceeds,
        "v2_degree_exceeds_V1": v2_exceeds,
        "classification": classification,
    }


# ---------------------------------------------------------------------------
# Inclusion-exclusion and Cantor-Schroeder-Bernstein
# ---------------------------------------------------------------------------


def inclusion_exclusion_count(sets: Sequence[set[object]]) -> int:
    """Return the union size using the inclusion-exclusion formula.

    The input is a finite sequence of finite sets. Singleton intersections
    are added, pairwise intersections are subtracted, triple intersections
    are added, and so on. The result is therefore the number of elements in
    the union of the supplied sets.
    """
    total = 0
    for subset_size in range(1, len(sets) + 1):
        sign = 1 if subset_size % 2 else -1
        for selected in combinations(sets, subset_size):
            intersection = set(selected[0])
            for current in selected[1:]:
                intersection.intersection_update(current)
            total += sign * len(intersection)
    return total


def cantor_schroeder_bernstein_bijection(
    a_set: set[object],
    b_set: set[object],
    f: dict[object, object],
    g: dict[object, object],
) -> dict[object, object]:
    """Construct a bijection from A to B from injections f: A -> B and g: B -> A.

    The construction uses the standard set-theoretic proof of the
    Cantor-Schroeder-Bernstein theorem. It is finite-set only, but the same
    layer construction extends to infinite sets.

    Raises:
        ValueError: If either supplied function is not an injection with the
            stated domain and codomain.
    """
    if set(f) != a_set:
        raise ValueError("f must have domain A.")
    if set(g) != b_set:
        raise ValueError("g must have domain B.")
    if not set(f.values()).issubset(b_set):
        raise ValueError("f must map A into B.")
    if not set(g.values()).issubset(a_set):
        raise ValueError("g must map B into A.")
    if len(set(f.values())) != len(f):
        raise ValueError("f must be injective.")
    if len(set(g.values())) != len(g):
        raise ValueError("g must be injective.")

    # Layer 0 contains the elements of A missed by g. Repeatedly apply
    # a -> g(f(a)) to find all elements that must be matched using f.
    core: set[object] = set()
    layer = set(a_set) - set(g.values())
    while layer:
        core.update(layer)
        layer = {g[f[a]] for a in layer}

    g_inverse = {value: key for key, value in g.items()}
    bijection = {
        a: f[a] if a in core else g_inverse[a]
        for a in a_set
    }

    if set(bijection) != a_set or set(bijection.values()) != b_set:
        raise RuntimeError("Internal error: constructed map is not a bijection.")
    return bijection


def solve_linear_congruence(
    a: int, b: int, m: int
) -> tuple[int, int] | None:
    """Solve ``a*x ≡ b (mod m)`` over the integers.

    Return ``(residue, period)`` when solutions exist, meaning that all
    solutions are ``x ≡ residue (mod period)``. Return ``None`` when the
    congruence has no solution.

    Raises:
        ValueError: If ``m`` is not positive.
    """
    if m <= 0:
        raise ValueError("m must be positive.")

    divisor = math.gcd(a, m)
    if b % divisor != 0:
        return None

    period = m // divisor
    if period == 1:
        return (0, 1)

    reduced_a = a // divisor
    reduced_b = b // divisor
    residue = (reduced_b * pow(reduced_a, -1, period)) % period
    return (residue, period)


def mod_inverse(a: int, m: int) -> int | None:
    """Multiplicative inverse of ``a`` modulo ``m``.

    Returns the unique ``x`` with ``0 <= x < m`` and ``a*x ≡ 1 (mod m)``,
    or ``None`` when no inverse exists (i.e. ``gcd(a, m) != 1``).
    """
    if m <= 0:
        raise ValueError("m must be positive.")
    try:
        return pow(a % m, -1, m)
    except ValueError:
        return None


# ---------------------------------------------------------------------------
# Circular arrangements and seating
# ---------------------------------------------------------------------------


def circular_permutations(n: int) -> int:
    """Number of circular arrangements of n distinct people: (n-1)!.

    Rotations are identified, reflections are not.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return math.factorial(max(n - 1, 0))


def circular_permutations_with_reflections(n: int) -> int:
    """Circular arrangements where a reflection counts as the same: (n-1)!/2.

    Only valid for n >= 3; for n <= 2 it equals :func:`circular_permutations`.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n <= 2:
        return circular_permutations(n)
    return math.factorial(n - 1) // 2


def circular_seating_with_gap(n: int, gap: int = 0) -> int:
    """Circular seating of n distinct people where consecutive people are
    separated by exactly `gap` empty seats.

    The seat pattern is forced up to rotation, so only the cyclic order of the
    people matters: the count is ``(n-1)!`` for any ``gap >= 0``.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if gap < 0:
        raise ValueError("gap must be non-negative.")
    return circular_permutations(n)


# ---------------------------------------------------------------------------
# Partitions
# ---------------------------------------------------------------------------


def integer_partitions(n: int) -> list[list[int]]:
    """All integer partitions of n, in non-increasing order."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    result: list[list[int]] = []

    def _helper(remaining: int, largest: int, current: list[int]) -> None:
        if remaining == 0:
            result.append(list(current))
            return
        for part in range(min(largest, remaining), 0, -1):
            current.append(part)
            _helper(remaining - part, part, current)
            current.pop()

    _helper(n, n, [])
    return result


def integer_partition_count(n: int) -> int:
    """Number p(n) of integer partitions of n."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    return len(integer_partitions(n))


def partition_of_n_into_k_parts(n: int, k: int) -> list[list[int]]:
    """Integer partitions of n into exactly k parts, non-increasing."""
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    return [part for part in integer_partitions(n) if len(part) == k]


def set_partitions_count(n: int, k: int) -> int:
    """Stirling number of the second kind S(n, k): partitions of n labelled
    objects into exactly k non-empty, unordered blocks."""
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    if k == 0:
        return 1 if n == 0 else 0
    if k > n:
        return 0
    return int(sp.functions.combinatorial.numbers.stirling(n, k))


def set_partitions(n: int, k: int) -> list[list[list[int]]]:
    """All partitions of {0, ..., n-1} into exactly k unordered blocks."""
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    if k == 0:
        return [[]] if n == 0 else []
    if k > n:
        return []
    blocks: list[list[int]] = []
    result: list[list[list[int]]] = []

    def _helper(element: int) -> None:
        if element == n:
            if len(blocks) == k:
                result.append([list(block) for block in blocks])
            return
        seen: set[tuple[int, ...]] = set()
        for index, block in enumerate(blocks):
            signature = tuple(sorted(block))
            if signature in seen:
                continue
            seen.add(signature)
            blocks[index].append(element)
            _helper(element + 1)
            blocks[index].pop()
        if len(blocks) < k:
            blocks.append([element])
            _helper(element + 1)
            blocks.pop()

    _helper(0)
    return result


# ---------------------------------------------------------------------------
# Pigeonhole
# ---------------------------------------------------------------------------


def pigeonhole_minimum_draws(pigeons: int, holes: int) -> int:
    """Smallest number of pigeons that forces two into the same hole."""
    if pigeons < 0 or holes <= 0:
        raise ValueError("pigeons must be non-negative and holes must be positive.")
    return max(0, pigeons - holes + 1)


def pigeonhole_minimum_holes(pigeons: int) -> int:
    """Minimum number of holes needed to guarantee a collision for `pigeons`."""
    if pigeons < 0:
        raise ValueError("pigeons must be non-negative.")
    return max(1, pigeons - 1)


# ---------------------------------------------------------------------------
# Graphs
# ---------------------------------------------------------------------------


def degree_sequence_is_graphical(degrees: Sequence[int]) -> bool:
    """True when `degrees` is a valid degree sequence of a simple graph.

    Uses the Erdos-Gallai criterion with the Havel-Hakimi reduction.
    """
    seq = sorted((int(d) for d in degrees), reverse=True)
    n = len(seq)
    if any(d < 0 or d >= n for d in seq):
        return False
    if sum(seq) % 2 != 0:
        return False
    remaining = list(seq)
    while remaining:
        remaining.sort(reverse=True)
        head = remaining.pop(0)
        if head == 0:
            break
        if len(remaining) < head:
            return False
        for index in range(head):
            remaining[index] -= 1
            if remaining[index] < 0:
                return False
    return True


def graph_euler_trail_conditions(degrees: Sequence[int]) -> dict[str, object]:
    """Euler trail/circuit conditions for a connected graph with these degrees.

    Returns a dict with the number of odd-degree vertices, whether an Euler
    circuit exists (0 odd vertices) and whether an Euler trail exists
    (0 or 2 odd vertices).
    """
    seq = [int(d) for d in degrees]
    odd = sum(1 for d in seq if d % 2 == 1)
    return {
        "odd_vertices": odd,
        "euler_circuit": odd == 0,
        "euler_trail": odd in (0, 2),
        "euler_path_start_choices": odd // 2 if odd == 2 else 0,
    }


def graph_has_hamiltonian_cycle(adjacency: Sequence[Sequence[int]]) -> bool:
    """True when the undirected graph with the given adjacency matrix has a
    Hamiltonian cycle. Brute force over permutations; intended for small n."""
    n = len(adjacency)
    if n < 3:
        return False
    for perm in permutations(range(n)):
        if all(adjacency[perm[i]][perm[(i + 1) % n]] for i in range(n)):
            return True
    return False


def graph_edge_count(degrees: Sequence[int]) -> int:
    """Number of edges implied by a degree sequence (handshaking lemma)."""
    return sum(int(d) for d in degrees) // 2


def complete_graph_info(n: int) -> dict[str, int]:
    """Vertices, edges and degrees of the complete graph K_n."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    return {
        "vertices": n,
        "edges": n * (n - 1) // 2,
        "degree": max(n - 1, 0),
    }


# ---------------------------------------------------------------------------
# Logic
# ---------------------------------------------------------------------------


def logic_truth_table(
    expression: str, variables: Sequence[str]
) -> list[dict[str, bool]]:
    """Full truth table of a propositional formula.

    `expression` is a sympy-parsable formula using the variables in
    `variables` (for example ``"(p & q) | ~p"``).
    """
    names = list(variables)
    if not names:
        raise ValueError("at least one variable is required.")
    formula = parse_expr(
        expression,
        local_dict={name: symbols(name) for name in names},
        transformations=standard_transformations
        + (implicit_multiplication_application,),
    )
    table: list[dict[str, bool]] = []
    for assignment in product([False, True], repeat=len(names)):
        values = dict(zip(names, assignment))
        row = {name: values[name] for name in names}
        row["result"] = bool(formula.subs(values))
        table.append(row)
    return table


def logic_evaluate(expression: str, assignment: dict[str, bool]) -> bool:
    """Evaluate a propositional formula under one truth assignment."""
    names = list(assignment)
    formula = parse_expr(
        expression,
        local_dict={name: symbols(name) for name in names},
        transformations=standard_transformations
        + (implicit_multiplication_application,),
    )
    return bool(formula.subs({k: bool(v) for k, v in assignment.items()}))


# ---------------------------------------------------------------------------
# Induction and recursion
# ---------------------------------------------------------------------------


def recursion_evaluate(
    function: Callable[[int, Callable[[int], int]], int], n: int
) -> int:
    """Evaluate a recursive function on ``n``, memoizing intermediate results.

    `function` takes two arguments: the current value and a callable used for
    the recursive call. For example::

        def fib(value, rec):
            if value < 2:
                return value
            return rec(value - 1) + rec(value - 2)

        recursion_evaluate(fib, 10)  # -> 55
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    cache: dict[int, int] = {}

    def _wrapped(value: int) -> int:
        if value in cache:
            return cache[value]
        result = function(value, _wrapped)
        cache[value] = result
        return result

    return _wrapped(n)


def induction_base_and_step(
    formula: Callable[[int], object], n_max: int = 10
) -> dict[str, object]:
    """Check a claimed induction formula on 0..n_max.

    Returns the list of values the formula takes and whether it is constant
    (the usual shape of an induction conclusion), so a student can test a
    guessed closed form before proving it.
    """
    if n_max < 0:
        raise ValueError("n_max must be non-negative.")
    values = [formula(n) for n in range(n_max + 1)]
    return {
        "values": values,
        "is_constant": len(set(map(str, values))) == 1,
        "constant_value": values[0] if len(set(map(str, values))) == 1 else None,
    }


def sum_of_powers(n: int, k: int) -> int:
    """1^k + 2^k + ... + n^k."""
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    return sum(value**k for value in range(1, n + 1))


def binomial_coefficient(n: int, k: int) -> int:
    """C(n, k), with 0 for k outside 0..n."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def binomial_expansion_coefficients(n: int) -> list[int]:
    """Coefficients of (1 + x)^n, i.e. [C(n,0), C(n,1), ..., C(n,n)]."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    return [math.comb(n, k) for k in range(n + 1)]


def combinations_count(n: int, k: int) -> int:
    """C(n, k): the number of k-element subsets of an n-element set.

    Returns 0 when k is outside 0..n, matching :func:`math.comb` semantics
    for valid inputs without raising.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def permutations_count(n: int, k: int) -> int:
    """P(n, k) = n!/(n-k)!: ordered selections of k distinct items."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    if k < 0 or k > n:
        return 0
    return math.perm(n, k)


# ---------------------------------------------------------------------------
# Binomial and Combinatorial Calculators (Exam Helpers)
# ---------------------------------------------------------------------------


def binomial_simplify(n: int, k: int) -> dict:
    """
    Evaluate and explain binomial coefficient C(n, k).

    Returns a dict with:
    - "value": the computed value (0 if k<0 or k>n)
    - "defined": True if 0 <= k <= n, else False
    - "symmetry": C(n, k) == C(n, n-k) when defined
    - "factorial_form": string showing n!/(k!(n-k)!)
    - "product_form": string showing product form n*(n-1)*...*(n-k+1)/k!
    - "convention": "C(n,k)=0 for k<0 or k>n"
    """
    if n < 0:
        raise ValueError("n must be non-negative.")

    defined = 0 <= k <= n
    if not defined:
        value = 0
    else:
        value = math.comb(n, k)

    result = {
        "value": value,
        "defined": defined,
        "convention": "C(n,k)=0 for k<0 or k>n",
    }

    if defined:
        result["symmetry"] = math.comb(n, k) == math.comb(n, n - k)
        result["factorial_form"] = f"{n}! / ({k}! * {n - k}!)"
        # Product form: n*(n-1)*...*(n-k+1) / k!
        if k == 0:
            result["product_form"] = "1 (empty product)"
        else:
            num_terms = " * ".join(str(n - i) for i in range(k))
            result["product_form"] = f"({num_terms}) / {k}!"
    else:
        result["symmetry"] = None
        result["factorial_form"] = "undefined (k outside 0..n)"
        result["product_form"] = "undefined (k outside 0..n)"

    return result


def binomial_expansion(n: int, x: int | float = 1, y: int | float = 1) -> dict:
    """
    Binomial expansion of (x + y)^n.

    Returns a dict with:
    - "terms": list of dicts with "k", "coefficient", "monomial" (e.g. "C(n,k)*x^{n-k}*y^k")
    - "value": numeric value of (x + y)^n
    - "coefficients": list of binomial coefficients [C(n,0), C(n,1), ..., C(n,n)]
    """
    if n < 0:
        raise ValueError("n must be non-negative.")

    terms = []
    coefficients = []
    for k in range(n + 1):
        coeff = math.comb(n, k)
        coefficients.append(coeff)
        if k == 0:
            monomial = f"x^{n}"
        elif k == n:
            monomial = f"y^{n}"
        elif k == 1:
            monomial = f"x^{n-1}*y"
        elif k == n - 1:
            monomial = f"x*y^{n-1}"
        else:
            monomial = f"x^{n-k}*y^{k}"
        terms.append({
            "k": k,
            "coefficient": coeff,
            "monomial": f"{coeff}*{monomial}" if coeff != 1 else monomial
        })

    value = (x + y) ** n
    return {
        "terms": terms,
        "value": value,
        "coefficients": coefficients,
    }


def binomial_identity_check(n: int, m: int, r: int) -> dict:
    """
    Verify Vandermonde's convolution in two index conventions.

    Returns a dict with:
    - "form_a_sum": sum_{k=0}^{r} C(n,k)*C(m,r-k)
    - "form_b_sum": sum_{k=a}^{r} C(n,r-k)*C(m,k) where a = r - min(n,m)
    - "right_side": C(n+m, r)
    - "form_a_matches": True if form_a_sum == right_side
    - "form_b_matches": True if form_b_sum == right_side
    - "lower_limit_a": the smallest valid lower limit a
    """
    if n < 0 or m < 0 or r < 0:
        raise ValueError("n, m, r must be non-negative.")

    # Form A: sum_{k=0}^{r} C(n,k) * C(m, r-k)
    form_a_sum = 0
    for k in range(0, r + 1):
        form_a_sum += math.comb(n, k) * math.comb(m, r - k)

    # Form B: sum_{k=a}^{r} C(n, r-k) * C(m, k) where a = r - min(n, m)
    a = r - min(n, m)
    form_b_sum = 0
    for k in range(max(0, a), r + 1):
        form_b_sum += math.comb(n, r - k) * math.comb(m, k)

    right_side = math.comb(n + m, r)

    return {
        "form_a_sum": form_a_sum,
        "form_b_sum": form_b_sum,
        "right_side": right_side,
        "form_a_matches": form_a_sum == right_side,
        "form_b_matches": form_b_sum == right_side,
        "lower_limit_a": a,
        "convention": "Form A: k from 0 to r; Form B: k from a to r where a = r - min(n,m)"
    }


def multiset_coefficient(n: int, k: int) -> dict:
    """
    Multiset coefficient: C(n + k - 1, k) - number of ways to choose k items
    from n types with repetition allowed (stars and bars).

    Returns a dict with:
    - "value": C(n + k - 1, k)
    - "closed_form": "C(n + k - 1, k) = (n+k-1)! / (k! * (n-1)!)"
    - "interpretation": "Ways to choose k items from n types with repetition"
    """
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    if n == 0:
        value = 1 if k == 0 else 0
    else:
        value = math.comb(n + k - 1, k)

    return {
        "value": value,
        "closed_form": f"C({n} + {k} - 1, {k}) = {n + k - 1}! / ({k}! * {n - 1}!)",
        "interpretation": "Ways to choose k items from n types with repetition allowed",
        "convention": "C(n+k-1, k) for n>0; returns 1 for n=k=0, 0 for n=0,k>0"
    }


def hockey_stick(n: int, r: int) -> dict:
    """
    Hockey-stick identity: sum_{i=r}^{n} C(i, r) = C(n+1, r+1).

    Returns a dict with:
    - "sum": sum_{i=r}^{n} C(i, r)
    - "closed_form": C(n+1, r+1)
    - "agrees": True if they match
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative.")
    if r > n:
        return {
            "sum": 0,
            "closed_form": 0,
            "agrees": True,
            "convention": "Sum is 0 when r > n (empty sum)"
        }

    total = 0
    for i in range(r, n + 1):
        total += math.comb(i, r)

    closed_form = math.comb(n + 1, r + 1)

    return {
        "sum": total,
        "closed_form": closed_form,
        "agrees": total == closed_form,
        "convention": "Sum from i=r to n of C(i,r) = C(n+1, r+1)"
    }


def binom_row(n: int) -> list[int]:
    """
    The full row of binomial coefficients for (1+x)^n: [C(n,0), C(n,1), ..., C(n,n)].

    Alias for binomial_expansion_coefficients.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return [math.comb(n, k) for k in range(n + 1)]


def choose_arrange_breakdown(n: int, k: int, r: int) -> dict:
    """
    Decompose "choose then arrange": pick k from n objects, then order r of the
    k chosen ones.  Total: C(n, k) * P(k, r) = C(n, k) * k!/(k-r)!.

    This is the standard exam decomposition, e.g. "a committee of k from n people,
    with a chair and a vice-chair" is C(n,k) * k * (k-1) = C(n,k) * P(k,2).

    Returns a dict with:
    - "choose": C(n, k)
    - "arrange": P(k, r) = k!/(k-r)!  (k! when r == k)
    - "product": C(n, k) * P(k, r)
    - "factorial_ratio": n!/(n-k)! * k!/(k-r)!  (the n!/(n-k)! part alone when r == k)
    - "convention": "C(n,k)=0 for k<0 or k>n; P(k,r)=0 for r<0 or r>k"
    """
    if n < 0 or k < 0 or r < 0:
        raise ValueError("n, k, r must be non-negative.")

    choose = math.comb(n, k) if 0 <= k <= n else 0
    arrange = math.perm(k, r) if 0 <= r <= k else 0
    product = choose * arrange

    if 0 <= k <= n and 0 <= r <= k:
        # C(n,k) * P(k,r) = n! / ((n-k)! * (k-r)!)
        factorial_ratio = math.factorial(n) // (
            math.factorial(n - k) * math.factorial(k - r)
        )
    else:
        factorial_ratio = None

    return {
        "choose": choose,
        "arrange": arrange,
        "product": product,
        "factorial_ratio": factorial_ratio,
        "convention": "C(n,k)=0 for k<0 or k>n; P(k,r)=0 for r<0 or r>k"
    }


def circular_permutation_count(
    n: int,
    distinguish_left_right: bool = True,
    rotations_identical: bool = True
) -> dict:
    """
    Resolve the three circular-seating variants explicitly:

    1. rotations identical, left/right distinguished -> (n-1)!
    2. rotations identical, left/right NOT distinguished (reflections also identical) -> (n-1)!/2
    3. rotations NOT identical (seats are fixed/labeled) -> n!

    Returns a dict with:
    - "value": the computed count
    - "formula": string representation of the formula used
    - "convention": description of which convention applies
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n == 0:
        return {
            "value": 1,
            "formula": "1 (empty arrangement)",
            "convention": "Empty table has 1 arrangement"
        }
    if n == 1:
        return {
            "value": 1,
            "formula": "1",
            "convention": "Single person has 1 arrangement regardless of convention"
        }
    if n == 2:
        if rotations_identical and not distinguish_left_right:
            return {
                "value": 1,
                "formula": "1",
                "convention": "Two people: rotations and reflections identical"
            }
        return {
            "value": 1,
            "formula": "1",
            "convention": "Two people: only one arrangement"
        }

    if not rotations_identical:
        value = math.factorial(n)
        formula = "n!"
        convention = "Seats are fixed/labeled (rotations distinct)"
    elif distinguish_left_right:
        value = math.factorial(n - 1)
        formula = "(n-1)!"
        convention = "Rotations identical, left/right distinguished (no reflection symmetry)"
    else:
        value = math.factorial(n - 1) // 2
        formula = "(n-1)!/2"
        convention = "Rotations identical, left/right NOT distinguished (reflections also identical)"

    return {
        "value": value,
        "formula": formula,
        "convention": convention,
        "parameters": {
            "distinguish_left_right": distinguish_left_right,
            "rotations_identical": rotations_identical
        }
    }


def surjection_count(n: int, k: int) -> dict:
    """
    Number of onto functions from an n-element set to a k-element set.

    Formula: k! * S(n,k) = sum_{j=0}^{k} (-1)^j * C(k,j) * (k-j)^n

    Returns a dict with:
    - "inclusion_exclusion": value via inclusion-exclusion sum
    - "stirling_sum": value via k! * S(n,k) using set_partitions_count
    - "value": the agreed value (if both match)
    - "agrees": True if both methods give same result
    """
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")

    if k == 0:
        inc_exc = 1 if n == 0 else 0
        stirling_val = 1 if n == 0 else 0
        return {
            "inclusion_exclusion": inc_exc,
            "stirling_sum": stirling_val,
            "value": inc_exc,
            "agrees": inc_exc == stirling_val,
            "convention": "S(n,0) = 1 if n=0 else 0"
        }

    if k > n:
        return {
            "inclusion_exclusion": 0,
            "stirling_sum": 0,
            "value": 0,
            "agrees": True,
            "convention": "No surjection possible when k > n"
        }

    # Inclusion-exclusion: sum_{j=0}^{k} (-1)^j * C(k,j) * (k-j)^n
    inc_exc = 0
    for j in range(k + 1):
        inc_exc += ((-1) ** j) * math.comb(k, j) * ((k - j) ** n)

    # Stirling: k! * S(n,k)
    stirling_val = math.factorial(k) * set_partitions_count(n, k)

    value = inc_exc if inc_exc == stirling_val else None

    return {
        "inclusion_exclusion": inc_exc,
        "stirling_sum": stirling_val,
        "value": value,
        "agrees": inc_exc == stirling_val,
        "convention": "k! * S(n,k) = sum_{j=0}^{k} (-1)^j C(k,j) (k-j)^n"
    }


def derangement_count(n: int) -> dict:
    """
    Derangement count D(n) with both inclusion-exclusion and recursive values.

    Returns a dict with:
    - "inclusion_exclusion": sum_{k=0}^{n} (-1)^k * n! / k!
    - "recursive": computed via D(n) = (n-1)*(D(n-1)+D(n-2)) with D(0)=1, D(1)=0
    - "value": the agreed value
    - "agrees": True if both methods match
    """
    if n < 0:
        raise ValueError("n must be non-negative.")

    # Inclusion-exclusion: n! * sum_{k=0}^{n} (-1)^k / k!
    inc_exc = round(math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1)))

    # Recursive: D(n) = (n-1)*(D(n-1)+D(n-2))
    if n == 0:
        recursive = 1
    elif n == 1:
        recursive = 0
    else:
        d = [1, 0]  # D(0), D(1)
        for i in range(2, n + 1):
            d.append((i - 1) * (d[i - 1] + d[i - 2]))
        recursive = d[n]

    value = inc_exc if inc_exc == recursive else None

    return {
        "inclusion_exclusion": inc_exc,
        "recursive": recursive,
        "value": value,
        "agrees": inc_exc == recursive,
        "convention": "D(n) = n! * sum_{k=0}^{n} (-1)^k/k! = (n-1)(D(n-1)+D(n-2))"
    }


def binomial_example_table(values: list[int] | None = None) -> list[dict]:
    """
    Generate sanity-check table for multiple n values.

    Given iterable of n values (default 0..8), returns list of dicts with:
    - n
    - binom_row: compact string of the row
    - n_factorial
    - derangements
    - partitions (integer partitions p(n))
    - multiset_coefficient (C(n+1, 2) = n*(n+1)/2)
    - circular (distinguish_left_right=True)
    - surjections_to_2 (surjections from n to 2)
    - agrees: all cross-checks passed
    """
    if values is None:
        values = list(range(0, 9))

    table = []
    for n in values:
        if n < 0:
            continue

        # Cross-check each value
        agrees = True

        # binom_row
        row = binom_row(n)
        row_sympy = [sp.binomial(n, k) for k in range(n + 1)]
        if row != row_sympy:
            agrees = False

        # n!
        fact = math.factorial(n)
        fact_math = math.factorial(n)
        if fact != fact_math:
            agrees = False

        # derangements
        der = derangements_count(n)
        der_inc_exc = round(math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1)))
        if der != der_inc_exc:
            agrees = False

        # partitions
        part = integer_partition_count(n)
        part_sympy = sp.functions.combinatorial.numbers.partition(n)
        if part != part_sympy:
            agrees = False

        # multiset: C(n+1, 2) = n*(n+1)/2
        mset = math.comb(n + 1, 2) if n >= 0 else 0
        mset_formula = n * (n + 1) // 2
        if mset != mset_formula:
            agrees = False

        # circular
        circ = circular_permutation_count(n, distinguish_left_right=True)["value"]
        circ_expected = math.factorial(n - 1) if n >= 1 else 1
        if circ != circ_expected:
            agrees = False

        # surjections to 2
        surj = surjection_count(n, 2)["value"]
        surj_expected = 2**n - 2 if n >= 2 else 0
        if surj != surj_expected:
            agrees = False

        table.append({
            "n": n,
            "binom_row": " ".join(str(c) for c in row),
            "n_factorial": fact,
            "derangements": der,
            "partitions": part,
            "multiset_coefficient": mset,
            "circular": circ,
            "surjections_to_2": surj,
            "agrees": agrees
        })

    return table


def binom_sanity_check(n: int, k: int) -> dict:
    """
    Small self-check: compute C(n,k) three ways and report agreement.

    Ways:
    1. Iterative product: n*(n-1)*...*(n-k+1) / k!
    2. math.comb
    3. math.factorial ratio: n! / (k! * (n-k)!)

    Returns dict with all three values and "agrees" boolean.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")

    if k < 0 or k > n:
        return {
            "iterative_product": 0,
            "math_comb": 0,
            "factorial_ratio": 0,
            "agrees": True,
            "convention": "C(n,k)=0 for k<0 or k>n"
        }

    # Method 1: Iterative product
    prod = 1
    for i in range(k):
        prod *= (n - i)
    prod //= math.factorial(k)

    # Method 2: math.comb
    comb_val = math.comb(n, k)

    # Method 3: Factorial ratio
    fact_ratio = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

    return {
        "iterative_product": prod,
        "math_comb": comb_val,
        "factorial_ratio": fact_ratio,
        "agrees": prod == comb_val == fact_ratio,
        "convention": "Three independent computations of C(n,k)"
    }


def binomial_coefficient_series(n: int) -> dict[int, int]:
    """
    First n binomial coefficients of (1+x)^n as dict mapping exponent -> coefficient.

    Useful for Vandermonde by hand: {0: C(n,0), 1: C(n,1), ..., n: C(n,n)}
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return {k: math.comb(n, k) for k in range(n + 1)}


# ---------------------------------------------------------------------------
# Counting calculators
# ---------------------------------------------------------------------------


def permutations_count_r(n: int, r: int) -> int:
    """P(n, r) = n!/(n-r)!: ordered selections of r distinct items from n.

    Raises ValueError if r > n.
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative.")
    if r > n:
        raise ValueError("r must not exceed n.")
    return math.perm(n, r)


def stars_and_bars(n: int, k: int) -> int:
    """Number of non-negative integer solutions to x1 + ... + xk = n.

    Formula: C(n + k - 1, k - 1) (stars and bars).
    """
    if n < 0 or k <= 0:
        raise ValueError("n must be non-negative and k must be positive.")
    return math.comb(n + k - 1, k - 1)


def stars_and_bars_positive(n: int, k: int) -> int:
    """Number of positive integer solutions to x1 + ... + xk = n.

    Formula: C(n - 1, k - 1). Returns 0 when n < k (impossible).
    """
    if n < 0 or k <= 0:
        raise ValueError("n must be non-negative and k must be positive.")
    if n < k:
        return 0
    return math.comb(n - 1, k - 1)


def multinomial_coefficient(n: int, parts: tuple[int, ...]) -> int:
    """n! / (p1! * p2! * ... * pk!) where sum(parts) == n.

    Multinomial coefficient for dividing n items into groups of sizes
    given by parts.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if sum(parts) != n:
        raise ValueError("Parts must sum to n.")
    result = math.factorial(n)
    for p in parts:
        result //= math.factorial(p)
    return result


def permutations_with_repetition(sizes: tuple[int, ...]) -> int:
    """n! / (n1! * n2! * ... * nk!) for permutations of a multiset.

    n = sum(sizes). Number of distinct arrangements of a multiset with
    given multiplicities.
    """
    if any(s < 0 for s in sizes):
        raise ValueError("All sizes must be non-negative.")
    total = sum(sizes)
    result = math.factorial(total)
    for s in sizes:
        result //= math.factorial(s)
    return result


def pigeonhole_min_boxes(holes: int, min_share: int) -> int:
    """Minimum items to guarantee min_share items in one hole.

    Formula: (min_share - 1) * holes + 1 (generalized pigeonhole principle).
    """
    if holes <= 0 or min_share <= 0:
        raise ValueError("holes and min_share must be positive.")
    return (min_share - 1) * holes + 1


# ---------------------------------------------------------------------------
# Graph calculators
# ---------------------------------------------------------------------------


def complete_graph(n: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Complete graph K_n: returns (vertices, edges).

    Vertices are 0..n-1; every pair of distinct vertices is an edge.
    Raises ValueError if n <= 0.
    """
    if n <= 0:
        raise ValueError("n must be positive.")
    verts = list(range(n))
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    return verts, edges


def cycle_graph(n: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Cycle graph C_n: returns (vertices, edges).

    Vertices are 0..n-1; edges connect i to (i+1) mod n.
    Raises ValueError if n < 3.
    """
    if n < 3:
        raise ValueError("n must be at least 3.")
    verts = list(range(n))
    edges = [(i, (i + 1) % n) for i in range(n)]
    return verts, edges


def complement_graph(
    verts: list[int], edges: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    """Complement of a simple undirected graph: returns the complement edge list.

    The complement has the same vertices and an edge (u, v) iff the original
    graph does not.
    """
    edge_set = {tuple(sorted(e)) for e in edges}
    comp_edges = []
    for i, u in enumerate(verts):
        for v in verts[i + 1 :]:
            if tuple(sorted((u, v))) not in edge_set:
                comp_edges.append((u, v))
    return comp_edges


def is_connected(verts: list[int], edges: list[tuple[int, int]]) -> bool:
    """True if the undirected graph (verts, edges) is connected.

    Empty graph and single-vertex graph are vacuously connected.
    """
    if len(verts) <= 1:
        return True
    adj: dict[int, list[int]] = {v: [] for v in verts}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    visited: set[int] = set()
    stack = [verts[0]]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        for nb in adj[node]:
            if nb not in visited:
                stack.append(nb)
    return len(visited) == len(verts)


def degree_sequence(
    verts: list[int], edges: list[tuple[int, int]]
) -> dict[int, int]:
    """Return a dict mapping each vertex to its degree."""
    deg = {v: 0 for v in verts}
    for u, v in edges:
        deg[u] = deg.get(u, 0) + 1
        deg[v] = deg.get(v, 0) + 1
    return deg


def eulerian_type(verts: list[int], edges: list[tuple[int, int]]) -> str:
    """Return the Eulerian type of the graph.

    Returns "Eulerian circuit" (connected, all even degrees),
    "Eulerian trail" (connected, exactly 2 odd degrees), or "Not Eulerian".
    """
    if not is_connected(verts, edges):
        return "Not Eulerian"
    deg = degree_sequence(verts, edges)
    odd = sum(1 for d in deg.values() if d % 2 == 1)
    if odd == 0:
        return "Eulerian circuit"
    if odd == 2:
        return "Eulerian trail"
    return "Not Eulerian"


def handshake_lemma_holds(edges: list[tuple[int, int]]) -> bool:
    """Check the handshake lemma: sum of degrees = 2 * |E|.

    Always True for a well-formed edge list; included as a sanity check.
    """
    deg: dict[int, int] = {}
    for u, v in edges:
        deg[u] = deg.get(u, 0) + 1
        deg[v] = deg.get(v, 0) + 1
    return sum(deg.values()) == 2 * len(edges)


# ---------------------------------------------------------------------------
# Congruence calculators
# ---------------------------------------------------------------------------


def linear_congruence_steps(a: int, c: int, m: int) -> dict[str, object]:
    """Step-by-step solution of a*x ≡ c (mod m).

    Returns a dict with:
      - "gcd": gcd(a, m)
      - "solvable": whether gcd(a, m) divides c
      - "reduced": (a', c', m') of the reduced congruence a'x ≡ c' (mod m')
      - "base_solution_mod_m_red": base solution x0 mod m'
      - "solutions": all gcd(a,m) solutions mod m
    Raises ValueError if m <= 0.
    """
    if m <= 0:
        raise ValueError("m must be positive.")
    divisor = math.gcd(a, m)
    solvable = c % divisor == 0
    result = {
        "gcd": divisor,
        "solvable": solvable,
    }
    if not solvable:
        result["reduced"] = None
        result["base_solution_mod_m_red"] = None
        result["solutions"] = []
        return result

    reduced_a = a // divisor
    reduced_c = c // divisor
    reduced_m = m // divisor
    result["reduced"] = (reduced_a, reduced_c, reduced_m)

    # Base solution: x0 = reduced_c * (reduced_a^-1 mod reduced_m) mod reduced_m
    if reduced_m == 1:
        base = 0
    else:
        base = (reduced_c * pow(reduced_a, -1, reduced_m)) % reduced_m
    result["base_solution_mod_m_red"] = base

    # All divisor solutions mod m: x = base + t * reduced_m for t = 0..divisor-1
    solutions = [(base + t * reduced_m) % m for t in range(divisor)]
    result["solutions"] = sorted(set(solutions))
    return result


def crt_general(system: list[list[int]]) -> tuple[int, int] | None:
    """General Chinese Remainder Theorem for non-coprime moduli.

    `system` is a list of [a, n] pairs meaning x ≡ a (mod n).
    Returns (x, M) where x ≡ solution (mod M), or None if inconsistent.
    """
    if not system:
        return (0, 1)
    x, m = system[0][0] % system[0][1], system[0][1]
    for a, n in system[1:]:
        a = a % n
        g = math.gcd(m, n)
        if (a - x) % g != 0:
            return None
        lcm = m * n // g
        # Solve x + m*t ≡ a (mod n) → m*t ≡ (a-x) (mod n)
        m_reduced = m // g
        n_reduced = n // g
        diff = (a - x) // g
        t = (diff * pow(m_reduced, -1, n_reduced)) % n_reduced
        x = (x + m * t) % lcm
        m = lcm
    return (x % m, m)


def mod_power(a: int, e: int, m: int) -> int:
    """Compute a^e mod m efficiently using modular exponentiation."""
    if m <= 0:
        raise ValueError("m must be positive.")
    if e < 0:
        raise ValueError("e must be non-negative.")
    return pow(a, e, m)


# ---------------------------------------------------------------------------
# Inclusion-exclusion calculators
# ---------------------------------------------------------------------------


def inclusion_exclusion_union(sets: Sequence[set[object]]) -> int:
    """Return |A1 U A2 U ... U Ak| using the inclusion-exclusion formula.

    Alias for :func:`inclusion_exclusion_count` with a name matching the
    notebooks' convention.
    """
    total = 0
    for subset_size in range(1, len(sets) + 1):
        sign = 1 if subset_size % 2 else -1
        for selected in combinations(sets, subset_size):
            intersection = set(selected[0])
            for current in selected[1:]:
                intersection.intersection_update(current)
            total += sign * len(intersection)
    return total


def onto_functions_count(m: int, n: int) -> int:
    """Number of onto functions from [m] to [n].

    Formula: sum_{k=0}^{n} (-1)^k * C(n,k) * (n-k)^m.
    Raises ValueError if m < 0 or n <= 0.
    """
    if m < 0 or n <= 0:
        raise ValueError("m must be non-negative and n must be positive.")
    total = 0
    for k in range(n + 1):
        total += ((-1) ** k) * math.comb(n, k) * ((n - k) ** m)
    return total


def derangements_inclusion_exclusion(n: int) -> int:
    """D(n): number of derangements of n elements via inclusion-exclusion.

    Formula: n! * sum_{k=0}^{n} (-1)^k / k!.
    Raises ValueError if n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return round(
        math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1))
    )


# ---------------------------------------------------------------------------
# Induction and recursion calculators
# ---------------------------------------------------------------------------


def verify_identity(lhs, rhs, n_max: int) -> bool:
    """Check whether lhs(n) == rhs(n) for all n in 0..n_max.

    Returns True if the identity holds for every n in the range, False
    otherwise. Raises ValueError if n_max < 0.
    """
    if n_max < 0:
        raise ValueError("n_max must be non-negative.")
    for n in range(n_max + 1):
        if lhs(n) != rhs(n):
            return False
    return True


def summation_identity_check(term_fn, closed_form, n_max: int) -> bool:
    """Check whether sum_{k=0}^{n} term_fn(k) == closed_form(n) for all n in 0..n_max.

    Returns True if the identity holds for every n in the range, False
    otherwise. Raises ValueError if n_max < 0.
    """
    if n_max < 0:
        raise ValueError("n_max must be non-negative.")
    for n in range(n_max + 1):
        lhs = sum(term_fn(k) for k in range(n + 1))
        if lhs != closed_form(n):
            return False
    return True


def fibonacci(n: int) -> int:
    """Fibonacci number F(n): F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2).

    Raises ValueError if n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def linear_recurrence(n: int, initial: tuple, coeffs: tuple) -> int:
    """Linear recurrence: a_n = sum(coeffs[j] * a_{n-1-j}) for j in 0..k-1.

    `initial` gives a_0..a_{k-1}; `coeffs` gives the recurrence coefficients.
    Raises ValueError if n < 0 or lengths mismatch.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    k = len(coeffs)
    if len(initial) != k:
        raise ValueError("Number of initial values must match number of coefficients.")
    if n < k:
        return initial[n]
    vals = list(initial)
    for i in range(k, n + 1):
        next_val = sum(coeffs[j] * vals[i - 1 - j] for j in range(k))
        vals.append(next_val)
    return vals[n]


# ---------------------------------------------------------------------------
# Logic calculators
# ---------------------------------------------------------------------------


def truth_table_logic(expression: str) -> list[dict[str, object]]:
    """Full truth table of a propositional formula.

    Parses `expression` using the internal :class:`_LogicParser` (supports
    not/¬/!, and/∧, or/∨, =>/->/→, <=>/↔, parentheses). Returns a list of
    dicts with "valuation" and "result" keys. Raises ValueError if the
    expression has no variables or cannot be parsed.
    """
    parser = _LogicParser(expression)
    ast = parser.parse()
    vars_sorted = sorted(_logic_variables(ast))
    if not vars_sorted:
        raise ValueError("at least one variable is required.")
    table: list[dict[str, object]] = []
    for values in product([False, True], repeat=len(vars_sorted)):
        valuation = dict(zip(vars_sorted, values, strict=True))
        result = _logic_eval(ast, valuation)
        table.append({"valuation": valuation, "result": result})
    return table


def is_contradiction(expression: str) -> bool:
    """True if the expression is false in every truth-table row."""
    table = truth_table_logic(expression)
    return all(not row["result"] for row in table)


def is_contingency(expression: str) -> bool:
    """True if the expression is neither a tautology nor a contradiction."""
    table = truth_table_logic(expression)
    results = [row["result"] for row in table]
    return any(results) and not all(results)


def logical_equivalence(expr1: str, expr2: str) -> bool:
    """True if two expressions are logically equivalent: they have the same
    truth value under every assignment to the union of their variables."""
    ast1 = _LogicParser(expr1).parse()
    ast2 = _LogicParser(expr2).parse()
    vars_sorted = sorted(_logic_variables(ast1) | _logic_variables(ast2))
    if not vars_sorted:
        raise ValueError("at least one variable is required.")
    for values in product([False, True], repeat=len(vars_sorted)):
        valuation = dict(zip(vars_sorted, values, strict=True))
        if _logic_eval(ast1, valuation) != _logic_eval(ast2, valuation):
            return False
    return True


def valid_argument(premises: list[str], conclusion: str) -> bool:
    """Check whether premises semantically entail the conclusion.

    Returns True if there is no truth assignment making all premises true
    and the conclusion false. Raises ValueError if any formula cannot be
    parsed.
    """
    all_vars: set[str] = set()
    parsed_premises = []
    for p in premises:
        ast = _LogicParser(p).parse()
        parsed_premises.append(ast)
        all_vars |= _logic_variables(ast)
    conclusion_ast = _LogicParser(conclusion).parse()
    all_vars |= _logic_variables(conclusion_ast)

    vars_sorted = sorted(all_vars)
    for values in product([False, True], repeat=len(vars_sorted)):
        valuation = dict(zip(vars_sorted, values, strict=True))
        premises_true = all(_logic_eval(ast, valuation) for ast in parsed_premises)
        if premises_true and not _logic_eval(conclusion_ast, valuation):
            return False
    return True


# ---------------------------------------------------------------------------
# Number theory calculators
# ---------------------------------------------------------------------------


def prime_factorization(n: int) -> dict[int, int]:
    """Return the prime factorization of n as {prime: exponent}.

    Raises ValueError if n <= 0.
    """
    if n <= 0:
        raise ValueError("n must be positive.")
    if n == 1:
        return {}
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def euler_totient(n: int) -> int:
    """Euler's totient function: count of 1 <= k <= n with gcd(k, n) = 1.

    Uses the product formula: phi(n) = n * prod_{p|n} (1 - 1/p).
    Raises ValueError if n <= 0.
    """
    if n <= 0:
        raise ValueError("n must be positive.")
    if n == 1:
        return 1
    result = n
    for p in prime_factorization(n):
        result = result // p * (p - 1)
    return result


# ---------------------------------------------------------------------------
# Polynomial calculators
# ---------------------------------------------------------------------------


def polynomial_divide(f, g):
    """Polynomial division: returns (quotient, remainder) such that f = q*g + r.

    `f` and `g` are sympy expressions. Uses sympy's `div`.
    """
    q, r = sp.div(f, g)
    return sp.expand(q), sp.expand(r)


def polynomial_roots(f):
    """Return roots of polynomial f as {root: multiplicity}.

    `f` is a sympy expression. Uses sympy's `roots`.
    """
    poly = sp.Poly(f)
    var = poly.gens[0]
    roots_dict = sp.roots(poly, var)
    return {sp.simplify(r): int(m) for r, m in roots_dict.items()}


def remainder_theorem(f, a):
    """Remainder when f(x) is divided by (x - a): equals f(a).

    `f` is a sympy expression; `a` is the value at which to evaluate.
    """
    poly = sp.Poly(f)
    var = poly.gens[0]
    return sp.simplify(f.subs(var, a))


def factor_theorem_check(f, a) -> bool:
    """True if (x - a) divides f, i.e. f(a) = 0."""
    return remainder_theorem(f, a) == 0


def lagrange_interpolation(points: list[tuple]):
    """Lagrange interpolation polynomial through the given points.

    `points` is a list of (x, y) tuples with distinct x-coordinates.
    Returns a sympy expression. Raises ValueError on repeated x-coordinates.
    """
    xs = [p[0] for p in points]
    if len(xs) != len(set(xs)):
        raise ValueError("Repeated x-coordinates are not allowed.")
    x_var = symbols("x")
    n = len(points)
    result = 0
    for i in range(n):
        xi, yi = points[i]
        term = yi
        for j in range(n):
            if i != j:
                xj = points[j][0]
                term *= (x_var - xj) / (xi - xj)
        result += term
    return sp.expand(result)


# ---------------------------------------------------------------------------
# Relations calculators
# ---------------------------------------------------------------------------


def relation_matrix(S, R) -> list[list[int]]:
    """Return the relation matrix M where M[i][j] = 1 iff (S[i], S[j]) in R.

    Rows and columns are ordered according to the iteration order of S.
    """
    S_list = list(S)
    n = len(S_list)
    index = {v: i for i, v in enumerate(S_list)}
    M = [[0] * n for _ in range(n)]
    for a, b in R:
        if a in index and b in index:
            M[index[a]][index[b]] = 1
    return M


def reflexive_closure(S, R) -> set[tuple]:
    """Return the reflexive closure of R on S: R U {(x, x) : x in S}."""
    result = set(R)
    for x in S:
        result.add((x, x))
    return result


def symmetric_closure(S, R) -> set[tuple]:
    """Return the symmetric closure of R on S: R U {(b, a) : (a, b) in R}."""
    result = set(R)
    for a, b in R:
        result.add((b, a))
    return result


def transitive_closure(S, R) -> set[tuple]:
    """Return the transitive closure of R on S using fixed-point iteration."""
    result = set(R)
    changed = True
    while changed:
        changed = False
        for a, b in list(result):
            for c, d in list(result):
                if b == c and (a, d) not in result:
                    result.add((a, d))
                    changed = True
    return result


def equivalence_classes(S, R) -> list[set]:
    """Return the equivalence classes of equivalence relation R on S.

    Uses union-find to group elements.
    """
    parent = {x: x for x in S}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[px] = py

    for a, b in R:
        if a in parent and b in parent:
            union(a, b)

    groups: dict[int, set] = {}
    for x in S:
        groups.setdefault(find(x), set()).add(x)

    return list(groups.values())


def hasse_edges(S, R) -> list[tuple]:
    """Return Hasse diagram edges (cover relations) of partial order R on S.

    Returns [] if R is not a partial order on S. A pair (x, z) is a cover
    when x R z, x != z, and no y exists with x R y R z and x != y != z.
    """
    if not is_partial_order(S, R):
        return []
    S_list = list(S)
    edges = []
    for x in S_list:
        for z in S_list:
            if x != z and (x, z) in R:
                is_cover = True
                for y in S_list:
                    if x != y and y != z and (x, y) in R and (y, z) in R:
                        is_cover = False
                        break
                if is_cover:
                    edges.append((x, z))
    return edges


# ---------------------------------------------------------------------------
# Sets and functions calculators
# ---------------------------------------------------------------------------


def power_set(items) -> list[frozenset]:
    """Return the power set of `items` as a list of frozensets.

    Includes the empty set and the full set.
    """
    items = list(items)
    result: list[frozenset] = []
    for r in range(len(items) + 1):
        for combo in combinations(items, r):
            result.append(frozenset(combo))
    return result


def cartesian_product(A, B) -> set[tuple]:
    """Return the cartesian product A x B as a set of (a, b) tuples."""
    return {(a, b) for a in A for b in B}


def image_of(domain, f) -> set:
    """Return the image of `domain` under function `f`: {f(x) : x in domain}."""
    return {f(x) for x in domain}


def preimage_of(domain, f, target) -> set:
    """Return the preimage of `target` under `f` within `domain`: {x : f(x) = target}."""
    return {x for x in domain if f(x) == target}


def compose_functions(f, g):
    """Return the composition f ∘ g: x ↦ f(g(x))."""
    return lambda x: f(g(x))


# ---------------------------------------------------------------------------
# Binomial theorem calculators
# ---------------------------------------------------------------------------


def binomial_expansion_terms(
    n: int, a: int | float = 1, b: int | float = 1
) -> list[dict]:
    """Terms of (a*x + b*y)^n as a list of dicts.

    Each dict has keys "k", "x_power", "y_power", "coefficient".
    With default a=b=1, this is the expansion of (x + y)^n.
    Raises ValueError if n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    terms = []
    for k in range(n + 1):
        coeff = math.comb(n, k) * (a ** (n - k)) * (b ** k)
        terms.append({
            "k": k,
            "x_power": n - k,
            "y_power": k,
            "coefficient": coeff,
        })
    return terms


def binomial_term_coefficient(
    a_exp, b_exp, nn, x_power, y_power, a_coeff, b_coeff
) -> int:
    """Coefficient of x^x_power * y^y_power in (a_coeff*x^a_exp + b_coeff*y^b_exp)^nn.

    Returns 0 if the term does not exist (powers not compatible or k out of range).
    """
    if x_power % a_exp != 0 or y_power % b_exp != 0:
        return 0
    k = x_power // a_exp
    if nn - k != y_power // b_exp:
        return 0
    if k < 0 or k > nn:
        return 0
    return math.comb(nn, k) * (a_coeff ** k) * (b_coeff ** (nn - k))


def binomial_theorem_check(n: int) -> bool:
    """Check that sum_{k=0}^{n} C(n, k) = 2^n.

    Raises ValueError if n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return sum(math.comb(n, k) for k in range(n + 1)) == 2 ** n


def pascal_row(n: int) -> list[int]:
    """Row n of Pascal's triangle: [C(n,0), C(n,1), ..., C(n,n)].

    Raises ValueError if n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    return [math.comb(n, k) for k in range(n + 1)]


