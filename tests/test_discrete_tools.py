# Run with:  uv run pytest
from math import comb, factorial

import pytest
import sympy as sp
from sympy import Poly, expand, symbols

from discrete_tools import (
    bipartite_degree_check,
    check_totient_options,
    classify_function_finite,
    mod_inverse,
    classify_linear_function_descriptor,
    classify_relation,
    coefficient_matches_options,
    coefficient_of_monomial,
    congruences_system_solver,
    count_permutations_subsequence,
    count_permutations_with_constraints,
    derangements_count,
    divide_with_remainder,
    empty_set_option_truths,
    evaluate_set_expression,
    find_equivalent_set_options,
    get_combinations,
    get_derangements,
    get_permutations,
    get_r_combinations,
    get_r_permutations,
    hypercube_edges,
    hypercube_info,
    hypercube_vertices,
    is_antisymmetric,
    is_equivalence_relation,
    is_irreflexive,
    is_partial_order,
    is_prime,
    is_reflexive,
    is_symmetric,
    is_transitive,
    lcm,
    match_answers,
    minimum_selections_for_sum,
    polynomial_extended_gcd,
    polynomial_gcd,
    primes_below,
    recursive_piecewise_value,
    seating_count_two_tables,
    subset_count_size,
    subset_parity_counts_1_to_n,
    tautology_checker,
    totient_prime_product,
    transitive_closure,
    truth_table_logic,
    valid_argument,
    # Additional new functions needed by notebooks
    complement_graph,
    complete_graph,
    cycle_graph,
    degree_sequence,
    eulerian_type,
    handshake_lemma_holds,
    prime_factorization,
    euler_totient,
    polynomial_divide,
    polynomial_roots,
    remainder_theorem,
    factor_theorem_check,
    lagrange_interpolation,
    relation_matrix,
    reflexive_closure,
    symmetric_closure,
    equivalence_classes,
    hasse_edges,
    cartesian_product,
    image_of,
    preimage_of,
    compose_functions,
    binomial_expansion_terms,
    binomial_term_coefficient,
    binomial_theorem_check,
    pascal_row,
    fibonacci,
    summation_identity_check,
    verify_identity,
    linear_recurrence,
    stars_and_bars,
    stars_and_bars_positive,
    pigeonhole_min_boxes,
    multinomial_coefficient,
    permutations_with_repetition,
    permutations_count_r,
    derangements_inclusion_exclusion,
    is_connected,
    inclusion_exclusion_union,
    onto_functions_count,
    is_contradiction,
    is_contingency,
    logical_equivalence,
    power_set,
    linear_congruence_steps,
    crt_general,
    mod_power,
)

x, y = symbols("x y")


# Number theory
def test_is_prime_small():
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(5)
    assert is_prime(7)
    assert not is_prime(0)
    assert not is_prime(1)
    assert not is_prime(4)
    assert not is_prime(9)


def test_is_prime_larger():
    assert is_prime(101)
    assert is_prime(103)
    assert not is_prime(100)
    assert not is_prime(102)


def test_primes_below():
    assert primes_below(10) == [2, 3, 5, 7]
    assert primes_below(2) == []
    assert 97 in primes_below(100)
    assert 100 not in primes_below(100)


def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(3, 5) == 15
    assert lcm(12, 18) == 36
    assert lcm(7, 1) == 7


def test_totient_prime_product():
    assert totient_prime_product(101, 103) == 100 * 102


def test_totient_prime_product_invalid():
    with pytest.raises(ValueError):
        totient_prime_product(4, 6)
    with pytest.raises(ValueError):
        totient_prime_product(5, 3)  # p > q


def test_mod_inverse_exists():
    assert mod_inverse(3, 8) == 3      # 3*3 = 9 ≡ 1 mod 8
    assert mod_inverse(5, 8) == 5      # 5*5 = 25 ≡ 1 mod 8
    assert mod_inverse(5, 6) == 5      # 5*5 = 25 ≡ 1 mod 6
    assert mod_inverse(1, 7) == 1
    assert mod_inverse(2, 7) == 4      # 2*4 = 8 ≡ 1 mod 7


def test_mod_inverse_none():
    assert mod_inverse(4, 8) is None   # gcd(4,8) = 4
    assert mod_inverse(2, 6) is None   # gcd(2,6) = 2
    assert mod_inverse(0, 6) is None   # gcd(0,6) = 6


def test_mod_inverse_invalid_modulus():
    with pytest.raises(ValueError):
        mod_inverse(3, 0)
    with pytest.raises(ValueError):
        mod_inverse(3, -5)


def test_check_totient_options():
    result = check_totient_options(["p*q - p - q + 1", "p*q - 1", "p*q - p - q - 1"])
    assert result["p*q - p - q + 1"] is True
    assert result["p*q - 1"] is False
    assert result["p*q - p - q - 1"] is False


def test_divide_with_remainder(capsys):
    q, r = divide_with_remainder(17, 5)
    assert q == 3 and r == 2
    q2, r2 = divide_with_remainder(100, 7)
    assert q2 == 14 and r2 == 2


# Chinese Remainder Theorem
def test_crt_exam_q4(capsys):
    # x ≡ 1 (mod 2), x ≡ 1 (mod 5), x ≡ 7 (mod 9)  ->  {61 + 90k}
    x0, m = congruences_system_solver([[1, 2], [1, 5], [7, 9]])
    assert x0 == 61
    assert m == 90


def test_crt_satisfies_all_congruences(capsys):
    system = [[1, 2], [1, 5], [7, 9]]
    x0, _ = congruences_system_solver(system)
    for a, n in system:
        assert x0 % n == a


def test_crt_two_congruences(capsys):
    # x ≡ 3 (mod 5), x ≡ 1 (mod 7)
    x0, m = congruences_system_solver([[3, 5], [1, 7]])
    assert m == 35
    assert x0 % 5 == 3
    assert x0 % 7 == 1


# Polynomial operations
def test_polynomial_gcd_exam_q5():
    p1 = Poly(x**3 - 1, x)
    p2 = Poly(x**3 + 2 * x**2 + 2 * x + 1, x)
    g = polynomial_gcd(p1, p2)
    assert g == Poly(x**2 + x + 1, x, domain="QQ")


def test_polynomial_gcd_coprime():
    p1 = Poly(x + 1, x)
    p2 = Poly(x + 2, x)
    g = polynomial_gcd(p1, p2)
    assert g.degree() == 0  # gcd = monic constant


def test_polynomial_extended_gcd_bezout():
    p1 = Poly(x**3 - 1, x)
    p2 = Poly(x**3 + 2 * x**2 + 2 * x + 1, x)
    g, s, t = polynomial_extended_gcd(p1, p2)
    # s*p1 + t*p2 = gcd
    lhs = sp.expand(s.as_expr() * p1.as_expr() + t.as_expr() * p2.as_expr())
    assert lhs == sp.expand(g.as_expr())
    assert g == Poly(x**2 + x + 1, x, domain="QQ")


# Recursive sequences
def test_recursive_piecewise_exam_q7():
    result = recursive_piecewise_value(
        n=5,
        initial_values={0: 2, 1: 3},
        even_rule=lambda n, a: a(n - 1) + n,
        odd_rule=lambda n, a: a(n - 1) + 2 * a(n - 2),
    )
    assert result == 37


def test_recursive_piecewise_base_cases():
    def even(n, a):
        return a(n - 1) + n

    def odd(n, a):
        return a(n - 1) + 2 * a(n - 2)

    assert recursive_piecewise_value(0, {0: 2, 1: 3}, even, odd) == 2
    assert recursive_piecewise_value(1, {0: 2, 1: 3}, even, odd) == 3


def test_recursive_piecewise_invalid():
    with pytest.raises(ValueError):
        recursive_piecewise_value(
            -1, {0: 1}, lambda n, a: a(n - 1), lambda n, a: a(n - 1)
        )


# Combinatorics -- subsets and parity
def test_subset_count_size():
    assert subset_count_size(5, 2) == 10
    assert subset_count_size(99, 49) == comb(99, 49)


def test_subset_parity_counts_n99():
    # {1, ..., 99}: 49 even numbers, 50 odd numbers
    counts = subset_parity_counts_1_to_n(99)
    assert counts["odd_even_and_even_odd"] == 2**97
    assert counts["odd_odd_and_even_even"] == 2**97
    assert counts["odd_odd"] == 2**98


# Derangements
def test_derangements_count_known_values():
    expected = {0: 1, 1: 0, 2: 1, 3: 2, 4: 9, 5: 44}
    for n, d in expected.items():
        assert derangements_count(n) == d, f"D({n}) expected {d}"


def test_get_derangements_abc():
    d = get_derangements("ABC")
    assert len(d) == 2
    assert set(d) == {"BCA", "CAB"}


def test_get_derangements_no_fixed_points():
    items = "ABCD"
    for perm in get_derangements(items):
        for c, orig in zip(perm, items, strict=True):
            assert c != orig


# Permutations and combinations
def test_get_permutations_count():
    assert len(get_permutations("ABCDE")) == 120


def test_get_r_permutations():
    assert len(get_r_permutations("ABCD", 2)) == 12  # P(4,2)


def test_get_r_combinations():
    assert len(get_r_combinations("ABCD", 2)) == 6  # C(4,2)


def test_get_combinations_all_nonempty():
    # 2^3 - 1 = 7 non-empty subsets of a 3-element set
    assert len(get_combinations("ABC")) == 7


# Permutation constraint counting  (exam Q17)
def test_count_no_adjacent_pairs():
    # None of AB, BC, CD as contiguous substrings
    # I-E: 120 - (24+24+24) + (6+6+6) - 2 = 56 -> 120 - 56 = 64
    count = count_permutations_with_constraints(
        "ABCDE", must_not_contain_any=["AB", "BC", "CD"]
    )
    assert count == 64


def test_count_exactly_one_of():
    # Exactly one of AB, CD: |AB| + |CD| - 2|AB&CD| = 24+24-12 = 36
    count = count_permutations_with_constraints("ABCDE", exactly_one_of=["AB", "CD"])
    assert count == 36


def test_count_must_contain_all():
    # AB as a contiguous block -> 4! = 24
    count = count_permutations_with_constraints("ABCDE", must_contain_all=["AB"])
    assert count == 24


def test_count_subsequence_ace():
    # A, C, E in relative order (non-contiguous): 5!/3! = 20
    count = count_permutations_subsequence("ABCDE", "ACE")
    assert count == 20


# Pigeonhole
def test_minimum_selections_for_sum():
    # Numbers 1-9, target sum 10: pairs (1,9),(2,8),(3,7),(4,6), singleton 5 -> 4+1+1=6
    assert minimum_selections_for_sum(list(range(1, 10)), 10) == 6


def test_minimum_selections_no_pair():
    assert minimum_selections_for_sum([1, 2, 3], 10) is None


# Logic / tautology checker
def test_tautology_contrapositive():
    assert tautology_checker("(p => q) <=> (not q => not p)")["is_tautology"] is True


def test_tautology_implication_as_disjunction():
    assert tautology_checker("(p => q) <=> (not p or q)")["is_tautology"] is True


def test_tautology_demorgan_exam_q14():
    assert (
        tautology_checker("(not p or not q) => (not (p and q))")["is_tautology"] is True
    )


def test_not_tautology_biconditional():
    assert tautology_checker("p <=> q")["is_tautology"] is False


def test_tautology_table_row_count():
    # 2 variables -> 4 rows in truth table
    result = tautology_checker("p or q")
    assert len(result["truth_table"]) == 4


# Set expressions
def test_set_expression_exam_q10():
    U = set(range(8))
    sets = {"A": {0, 1, 2, 4}, "B": {0, 1, 3, 5}, "C": {0, 2, 3, 6}, "U": U}
    expr = (
        "(A inter B) without C union (B inter C) without A union (C inter A) without B"
    )
    assert evaluate_set_expression(expr, sets, U) == {1, 2, 3}


def test_set_expression_demorgan_exam_q12():
    U = set(range(10))
    sets = {"A": {0, 2, 4, 6, 8}, "B": {1, 2, 3, 4, 5}, "C": {3, 4, 5, 6, 7}, "U": U}
    lhs = evaluate_set_expression("A inter ~(B without C)", sets, U)
    rhs = evaluate_set_expression("(A inter ~B) union (A inter C)", sets, U)
    assert lhs == rhs


def test_find_equivalent_set_options():
    U = set(range(10))
    sets = {"A": {0, 2, 4, 6, 8}, "B": {1, 2, 3, 4, 5}, "C": {3, 4, 5, 6, 7}, "U": U}
    options = ["(A inter ~B) union (A inter C)", "A inter ~B inter C"]
    matches = find_equivalent_set_options("A inter ~(B without C)", options, sets, U)
    assert "(A inter ~B) union (A inter C)" in matches
    assert "A inter ~B inter C" not in matches


def test_empty_set_option_truths():
    t = empty_set_option_truths()
    assert t["{∅}"] is True
    assert t["∅"] is False
    assert t["{{∅}}"] is False
    assert t["{x ∈ ℝ : x < x}"] is False


# match_answers helper
def test_match_answers_numeric():
    assert match_answers(6, ["5", "6", "7", "None of these"]) == ["6"]


def test_match_answers_falls_back_to_none_of_these():
    assert match_answers(6, ["5", "None of these"]) == ["None of these"]


# Function classification
def test_classify_function_finite_injective_only():
    r = classify_function_finite(range(0, 10), range(0, 30), lambda n: 2 * n + 7)
    assert r["injective"] is True
    assert r["surjective"] is False
    assert r["classification"] == "Injective but not surjective"


def test_classify_function_finite_bijective():
    r = classify_function_finite(range(5), range(5), lambda n: (n + 1) % 5)
    assert r["injective"] is True
    assert r["surjective"] is True


def test_classify_function_finite_not_well_defined():
    # f: {0..4} -> {0,1,2}, f(x)=x^2  -- f(2)=4 is outside codomain
    r = classify_function_finite(range(5), range(3), lambda n: n**2)
    assert r["well_defined"] is False


def test_classify_linear_function_descriptor_injective():
    r = classify_linear_function_descriptor("f: NN -> NN, f(x) = 2x + 7")
    assert r["injective"] is True
    assert r["surjective"] is False
    assert r["classification"] == "Injective but not surjective"


def test_classify_linear_function_descriptor_invalid():
    with pytest.raises(ValueError):
        classify_linear_function_descriptor("not a valid descriptor")


# Relations
def test_relation_divisibility_is_partial_order():
    S = {1, 2, 3, 4}
    R = {(a, b) for a in S for b in S if b % a == 0}
    assert is_reflexive(S, R)
    assert is_antisymmetric(R)
    assert is_transitive(R)
    assert not is_symmetric(R)
    assert is_partial_order(S, R)
    assert not is_equivalence_relation(S, R)


def test_relation_mod2_is_equivalence():
    S = {1, 2, 3, 4}
    R = {(a, b) for a in S for b in S if (a - b) % 2 == 0}
    assert is_reflexive(S, R)
    assert is_symmetric(R)
    assert is_transitive(R)
    assert is_equivalence_relation(S, R)
    # (1,3) and (3,1) both in R with 1 != 3
    assert not is_antisymmetric(R)


def test_classify_relation_well_order():
    S = {"a", "b", "c", "d"}
    R = {
        ("a", "a"),
        ("b", "b"),
        ("c", "c"),
        ("d", "d"),
        ("a", "b"),
        ("a", "c"),
        ("a", "d"),
        ("b", "c"),
        ("b", "d"),
        ("c", "d"),
    }
    c = classify_relation(S, R)
    assert "Well order" in c["classification"]


def test_classify_relation_equivalence():
    S = {"a", "b", "c", "d"}
    R = {("a", "a"), ("b", "b"), ("c", "c"), ("d", "d"), ("a", "d"), ("d", "a")}
    c = classify_relation(S, R)
    assert "Equivalence relation" in c["classification"]


def test_is_irreflexive():
    S = {1, 2, 3}
    R = {(1, 2), (2, 3), (1, 3)}
    assert is_irreflexive(S, R)
    assert not is_reflexive(S, R)


# Hypercube / graph theory
def test_hypercube_info_q3():
    info = hypercube_info(3)
    assert info["vertices"] == 8
    assert info["edges"] == 12
    assert info["degree"] == 3
    assert info["bipartite"] is True
    assert info["hamiltonian"] is True
    assert info["edge_count_check"] is True


def test_hypercube_vertex_and_edge_counts():
    for n in range(1, 6):
        assert len(hypercube_vertices(n)) == 2**n
        assert len(hypercube_edges(n)) == n * 2 ** (n - 1)


def test_hypercube_q1():
    info = hypercube_info(1)
    assert info["vertices"] == 2
    assert info["edges"] == 1


# Bipartite degree sequences  (exam Q8)
def test_bipartite_exists_without_multi_edges():
    r = bipartite_degree_check([5, 5, 5, 5], [4, 4, 4, 4, 4])
    assert r["classification"] == "Exists without multiple edges"


def test_bipartite_increase_v1_case1():
    # sum(V1)=7 < sum(V2)=9
    r = bipartite_degree_check([1, 2, 2, 2], [1, 2, 2, 2, 2])
    assert (
        r["classification"] == "Does not exist, but will if we increase a degree in V1"
    )


def test_bipartite_increase_v1_case2():
    # sum(V1)=16 < sum(V2)=25
    r = bipartite_degree_check([4, 4, 4, 4], [5, 5, 5, 5, 5])
    assert (
        r["classification"] == "Does not exist, but will if we increase a degree in V1"
    )


def test_bipartite_increase_v2():
    # sum(V1)=20 > sum(V2)=10
    r = bipartite_degree_check([5, 5, 5, 5], [2, 2, 2, 2, 2])
    assert (
        r["classification"] == "Does not exist, but will if we increase a degree in V2"
    )


# Monomial coefficient extraction  (exam Q20)
def test_coefficient_of_monomial_exam_q20():
    # (2x^3 - y^4)^10: term with x^15*y^20 comes from k=5, giving -C(10,5)*2^5
    poly = expand((2 * x**3 - y**4) ** 10)
    coeff = coefficient_of_monomial(poly, {"x": 15, "y": 20})
    assert coeff == -comb(10, 5) * 2**5  # -8064


def test_coefficient_matches_options():
    poly = expand((2 * x**3 - y**4) ** 10)
    options = ["-binomial(10,5)*2**5", "binomial(10,5)*2**5", "0"]
    matches = coefficient_matches_options(poly, {"x": 15, "y": 20}, options)
    assert "-binomial(10,5)*2**5" in matches
    assert "binomial(10,5)*2**5" not in matches
    assert "0" not in matches


# Circular seating  (exam Q15)
def test_seating_two_tables_with_lr_distinction():
    n = 3
    expected = sp.Rational(factorial(3 * n), 2 * n**2)
    assert seating_count_two_tables(n, distinguish_left_right=True) == expected


def test_seating_two_tables_no_lr_distinction():
    n = 3
    expected = sp.Rational(factorial(3 * n), 8 * n**2)
    assert seating_count_two_tables(n, distinguish_left_right=False) == expected


def test_seating_invalid_n():
    with pytest.raises(ValueError):
        seating_count_two_tables(0)


# Inclusion-exclusion and Cantor-Schroeder-Bernstein helpers
def test_inclusion_exclusion_count():
    import discrete_tools

    count_union = getattr(discrete_tools, "inclusion_exclusion_count", None)
    assert callable(count_union), "inclusion_exclusion_count is missing"

    a = {1, 2, 3}
    b = {3, 4}
    c = {4, 5}
    assert count_union([a, b, c]) == 5
    assert count_union([]) == 0


def test_cantor_schroeder_bernstein_bijection():
    import discrete_tools

    build_bijection = getattr(
        discrete_tools, "cantor_schroeder_bernstein_bijection", None
    )
    assert callable(build_bijection), (
        "cantor_schroeder_bernstein_bijection is missing"
    )

    a = {1, 2, 3}
    b = {4, 5, 6}
    f = {1: 4, 2: 5, 3: 6}
    g = {4: 2, 5: 3, 6: 1}

    h = build_bijection(a, b, f, g)
    assert set(h) == a
    assert set(h.values()) == b
    assert len(h) == len(a)


def test_cantor_schroeder_bernstein_rejects_non_injections():
    import discrete_tools

    build_bijection = getattr(
        discrete_tools, "cantor_schroeder_bernstein_bijection", None
    )
    assert callable(build_bijection), (
        "cantor_schroeder_bernstein_bijection is missing"
    )

    a = {1, 2, 3}
    b = {4, 5, 6}
    bad_f = {1: 4, 2: 4, 3: 6}
    good_g = {4: 2, 5: 3, 6: 1}
    with pytest.raises(ValueError):
        build_bijection(a, b, bad_f, good_g)


# Linear congruence solver
def test_solve_linear_congruence():
    import discrete_tools

    solve_linear_congruence = getattr(discrete_tools, "solve_linear_congruence", None)
    assert callable(solve_linear_congruence), "solve_linear_congruence is missing"

    assert solve_linear_congruence(6, 3, 27) == (5, 9)
    assert solve_linear_congruence(3, 4, 5) == (3, 5)
    assert solve_linear_congruence(5, 1, 27) == (11, 27)
    assert solve_linear_congruence(6, 4, 27) is None
    assert solve_linear_congruence(0, 9, 3) == (0, 1)

    with pytest.raises(ValueError):
        solve_linear_congruence(2, 1, 0)


# ---------------------------------------------------------------------------
# Circular arrangements
# ---------------------------------------------------------------------------


def test_circular_permutations():
    from discrete_tools import circular_permutations

    assert circular_permutations(1) == 1
    assert circular_permutations(2) == 1
    assert circular_permutations(3) == 2
    assert circular_permutations(4) == 6
    assert circular_permutations(5) == 24
    assert circular_permutations(6) == 120

    with pytest.raises(ValueError):
        circular_permutations(-1)


def test_circular_permutations_with_reflections():
    from discrete_tools import circular_permutations_with_reflections

    assert circular_permutations_with_reflections(3) == 1
    assert circular_permutations_with_reflections(4) == 3
    assert circular_permutations_with_reflections(5) == 12
    assert circular_permutations_with_reflections(2) == 1


def test_circular_seating_with_gap():
    from discrete_tools import circular_seating_with_gap

    assert circular_seating_with_gap(4, 0) == 6
    assert circular_seating_with_gap(5, 1) == 24
    assert circular_seating_with_gap(3, 1) == 2


# ---------------------------------------------------------------------------
# Partitions
# ---------------------------------------------------------------------------


def test_integer_partitions():
    from discrete_tools import integer_partitions

    assert integer_partitions(4) == [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]]
    assert integer_partitions(0) == [[]]
    assert len(integer_partitions(7)) == 15

    with pytest.raises(ValueError):
        integer_partitions(-1)


def test_integer_partition_count():
    from discrete_tools import integer_partition_count

    assert [integer_partition_count(n) for n in range(8)] == [1, 1, 2, 3, 5, 7, 11, 15]


def test_partition_of_n_into_k_parts():
    from discrete_tools import partition_of_n_into_k_parts

    assert partition_of_n_into_k_parts(5, 2) == [[4, 1], [3, 2]]
    assert partition_of_n_into_k_parts(5, 1) == [[5]]
    assert partition_of_n_into_k_parts(5, 5) == [[1, 1, 1, 1, 1]]


def test_set_partitions_count():
    from discrete_tools import set_partitions_count

    assert set_partitions_count(4, 2) == 7
    assert set_partitions_count(4, 1) == 1
    assert set_partitions_count(4, 4) == 1
    assert set_partitions_count(4, 5) == 0
    assert set_partitions_count(0, 0) == 1
    assert set_partitions_count(3, 2) == 3


def test_set_partitions_enumeration():
    from discrete_tools import set_partitions

    partitions = set_partitions(3, 2)
    assert len(partitions) == 3
    assert [[0, 1], [2]] in partitions
    assert [[0, 2], [1]] in partitions
    assert [[0], [1, 2]] in partitions


# ---------------------------------------------------------------------------
# Pigeonhole
# ---------------------------------------------------------------------------


def test_pigeonhole_minimum_draws():
    from discrete_tools import pigeonhole_minimum_draws

    assert pigeonhole_minimum_draws(10, 3) == 8
    assert pigeonhole_minimum_draws(5, 5) == 1
    assert pigeonhole_minimum_draws(3, 10) == 0

    with pytest.raises(ValueError):
        pigeonhole_minimum_draws(3, 0)


def test_pigeonhole_minimum_holes():
    from discrete_tools import pigeonhole_minimum_holes

    assert pigeonhole_minimum_holes(6) == 5
    assert pigeonhole_minimum_holes(1) == 1


# ---------------------------------------------------------------------------
# Graphs
# ---------------------------------------------------------------------------


def test_degree_sequence_is_graphical():
    from discrete_tools import degree_sequence_is_graphical

    assert degree_sequence_is_graphical([2, 2, 2]) is True
    assert degree_sequence_is_graphical([1, 1, 1, 1]) is True
    assert degree_sequence_is_graphical([3, 3, 2, 2]) is True
    assert degree_sequence_is_graphical([3, 3, 3, 1]) is False
    assert degree_sequence_is_graphical([1, 1, 1]) is False
    assert degree_sequence_is_graphical([4, 1, 1]) is False


def test_graph_euler_trail_conditions():
    from discrete_tools import graph_euler_trail_conditions

    circuit = graph_euler_trail_conditions([2, 2, 2, 2])
    assert circuit["odd_vertices"] == 0
    assert circuit["euler_circuit"] is True
    assert circuit["euler_trail"] is True

    path = graph_euler_trail_conditions([1, 1, 2, 2])
    assert path["odd_vertices"] == 2
    assert path["euler_circuit"] is False
    assert path["euler_trail"] is True

    neither = graph_euler_trail_conditions([1, 1, 1, 1])
    assert neither["euler_trail"] is False


def test_graph_has_hamiltonian_cycle():
    from discrete_tools import graph_has_hamiltonian_cycle

    triangle = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    assert graph_has_hamiltonian_cycle(triangle) is True

    path_graph = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
    assert graph_has_hamiltonian_cycle(path_graph) is False


def test_graph_edge_count():
    from discrete_tools import graph_edge_count

    assert graph_edge_count([2, 2, 2, 2]) == 4
    assert graph_edge_count([3, 3, 3, 3]) == 6


def test_complete_graph_info():
    from discrete_tools import complete_graph_info

    assert complete_graph_info(8) == {"vertices": 8, "edges": 28, "degree": 7}
    assert complete_graph_info(1) == {"vertices": 1, "edges": 0, "degree": 0}


# ---------------------------------------------------------------------------
# Logic
# ---------------------------------------------------------------------------


def test_logic_truth_table():
    from discrete_tools import logic_truth_table

    table = logic_truth_table("(p & q) | ~p", ["p", "q"])
    assert len(table) == 4
    assert table[0]["result"] is True
    assert table[2]["result"] is False

    contradiction = logic_truth_table("p & ~p", ["p"])
    assert all(row["result"] is False for row in contradiction)

    with pytest.raises(ValueError):
        logic_truth_table("p", [])


def test_logic_evaluate():
    from discrete_tools import logic_evaluate

    assert logic_evaluate("(p & q) | ~p", {"p": False, "q": False}) is True
    assert logic_evaluate("(p & q) | ~p", {"p": True, "q": False}) is False


# ---------------------------------------------------------------------------
# Induction and recursion
# ---------------------------------------------------------------------------


def test_recursion_evaluate():
    from discrete_tools import recursion_evaluate

    def fib(value, rec):
        if value < 2:
            return value
        return rec(value - 1) + rec(value - 2)

    assert recursion_evaluate(fib, 10) == 55
    assert recursion_evaluate(fib, 0) == 0

    def factorial(value, rec):
        if value <= 1:
            return 1
        return value * rec(value - 1)

    assert recursion_evaluate(factorial, 5) == 120

    with pytest.raises(ValueError):
        recursion_evaluate(fib, -1)


def test_induction_base_and_step():
    from discrete_tools import induction_base_and_step

    result = induction_base_and_step(lambda n: 1, 5)
    assert result["is_constant"] is True
    assert result["constant_value"] == 1

    varying = induction_base_and_step(lambda n: n * (n + 1) // 2, 4)
    assert varying["is_constant"] is False
    assert varying["values"] == [0, 1, 3, 6, 10]


def test_sum_of_powers():
    from discrete_tools import sum_of_powers

    assert sum_of_powers(4, 1) == 10
    assert sum_of_powers(3, 2) == 14
    assert sum_of_powers(3, 0) == 3


def test_binomial_coefficient():
    from discrete_tools import binomial_coefficient

    assert binomial_coefficient(10, 5) == 252
    assert binomial_coefficient(5, 0) == 1
    assert binomial_coefficient(5, 6) == 0


def test_binomial_expansion_coefficients():
    from discrete_tools import binomial_expansion_coefficients

    assert binomial_expansion_coefficients(4) == [1, 4, 6, 4, 1]
    assert binomial_expansion_coefficients(0) == [1]


def test_combinations_count():
    from discrete_tools import combinations_count

    assert combinations_count(10, 5) == 252
    assert combinations_count(96, 2) == 4560
    assert combinations_count(5, 0) == 1
    assert combinations_count(5, 6) == 0

    with pytest.raises(ValueError):
        combinations_count(-1, 2)


def test_permutations_count():
    from discrete_tools import permutations_count

    assert permutations_count(5, 2) == 20
    assert permutations_count(4, 4) == 24
    assert permutations_count(4, 5) == 0


def test_mod_inverse():
    from discrete_tools import mod_inverse

    assert mod_inverse(3, 17) == 6
    assert mod_inverse(6, 17) == 3
    assert mod_inverse(7, 17) == 5
    assert mod_inverse(8, 17) == 15
    assert mod_inverse(2, 4) is None

    with pytest.raises(ValueError):
        mod_inverse(3, 0)


# ---------------------------------------------------------------------------
# Binomial and Combinatorial Calculators (New Functions)
# ---------------------------------------------------------------------------


def test_binomial_simplify():
    from discrete_tools import binomial_simplify

    # Basic case
    result = binomial_simplify(5, 2)
    assert result["value"] == 10
    assert result["defined"] is True
    assert result["symmetry"] is True
    assert result["factorial_form"] == "5! / (2! * 3!)"
    assert "5 * 4" in result["product_form"]

    # Edge case k=0
    result = binomial_simplify(5, 0)
    assert result["value"] == 1
    assert result["defined"] is True
    assert result["product_form"] == "1 (empty product)"

    # Edge case k=n
    result = binomial_simplify(5, 5)
    assert result["value"] == 1
    assert result["defined"] is True

    # k > n -> 0
    result = binomial_simplify(5, 6)
    assert result["value"] == 0
    assert result["defined"] is False

    # k < 0 -> 0
    result = binomial_simplify(5, -1)
    assert result["value"] == 0
    assert result["defined"] is False

    # n=0
    result = binomial_simplify(0, 0)
    assert result["value"] == 1
    assert result["defined"] is True

    with pytest.raises(ValueError):
        binomial_simplify(-1, 2)


def test_binomial_expansion():
    from discrete_tools import binomial_expansion

    # (x+y)^3
    result = binomial_expansion(3)
    assert result["value"] == 8  # (1+1)^3
    assert result["coefficients"] == [1, 3, 3, 1]
    assert len(result["terms"]) == 4
    assert result["terms"][0]["coefficient"] == 1
    assert result["terms"][1]["coefficient"] == 3
    assert result["terms"][2]["coefficient"] == 3
    assert result["terms"][3]["coefficient"] == 1

    # Custom x, y
    result = binomial_expansion(2, x=2, y=3)
    assert result["value"] == 25  # (2+3)^2

    # n=0
    result = binomial_expansion(0)
    assert result["value"] == 1
    assert result["coefficients"] == [1]

    with pytest.raises(ValueError):
        binomial_expansion(-1)


def test_binomial_identity_check():
    from discrete_tools import binomial_identity_check

    # Standard Vandermonde: C(3+4, 2) = C(3,0)C(4,2) + C(3,1)C(4,1) + C(3,2)C(4,0)
    result = binomial_identity_check(3, 4, 2)
    assert result["form_a_sum"] == 21  # C(7,2) = 21
    assert result["form_b_sum"] == 21
    assert result["right_side"] == 21
    assert result["form_a_matches"] is True
    assert result["form_b_matches"] is True
    assert result["lower_limit_a"] == -1  # r - min(n,m) = 2 - 3 = -1

    # r > n+m
    result = binomial_identity_check(2, 2, 5)
    assert result["right_side"] == 0
    assert result["form_a_matches"] is True
    assert result["form_b_matches"] is True

    with pytest.raises(ValueError):
        binomial_identity_check(-1, 2, 3)


def test_multiset_coefficient():
    from discrete_tools import multiset_coefficient

    # Choose 3 from 2 types with repetition: C(2+3-1, 3) = C(4,3) = 4
    result = multiset_coefficient(2, 3)
    assert result["value"] == 4
    assert "C(2 + 3 - 1, 3)" in result["closed_form"]

    # n=0, k=0
    result = multiset_coefficient(0, 0)
    assert result["value"] == 1

    # n=0, k>0
    result = multiset_coefficient(0, 3)
    assert result["value"] == 0

    with pytest.raises(ValueError):
        multiset_coefficient(-1, 2)


def test_hockey_stick():
    from discrete_tools import hockey_stick

    # sum_{i=2}^4 C(i,2) = C(2,2)+C(3,2)+C(4,2) = 1+3+6 = 10 = C(5,3)
    result = hockey_stick(4, 2)
    assert result["sum"] == 10
    assert result["closed_form"] == 10
    assert result["agrees"] is True

    # r > n -> empty sum = 0
    result = hockey_stick(3, 5)
    assert result["sum"] == 0
    assert result["closed_form"] == 0
    assert result["agrees"] is True

    # r = n
    result = hockey_stick(5, 5)
    assert result["sum"] == 1  # C(5,5) = 1
    assert result["closed_form"] == 1  # C(6,6) = 1
    assert result["agrees"] is True

    with pytest.raises(ValueError):
        hockey_stick(-1, 2)


def test_binom_row():
    from discrete_tools import binom_row

    assert binom_row(0) == [1]
    assert binom_row(1) == [1, 1]
    assert binom_row(4) == [1, 4, 6, 4, 1]
    assert binom_row(5) == [1, 5, 10, 10, 5, 1]

    with pytest.raises(ValueError):
        binom_row(-1)


def test_choose_arrange_breakdown():
    from discrete_tools import choose_arrange_breakdown

    # n=5, k=2, r=2: C(5,2)*P(2,2) = 10*2 = 20 = 5!/(3!*0!) = 20
    result = choose_arrange_breakdown(5, 2, 2)
    assert result["choose"] == 10
    assert result["arrange"] == 2
    assert result["product"] == 20
    assert result["factorial_ratio"] == 20

    # r < k: arrange r of the k chosen -> P(k,r) = k!/(k-r)!
    result = choose_arrange_breakdown(5, 2, 1)
    assert result["choose"] == 10
    assert result["arrange"] == 2  # P(2,1)
    assert result["product"] == 20
    assert result["factorial_ratio"] == 20  # 5!/(3!*1!) = 20

    result = choose_arrange_breakdown(10, 3, 2)
    assert result["choose"] == 120
    assert result["arrange"] == 6  # P(3,2)
    assert result["product"] == 720
    assert result["factorial_ratio"] == 720  # 10!/(7!*1!) = 720

    # r > k is not meaningful: no arrangements
    result = choose_arrange_breakdown(5, 2, 3)
    assert result["choose"] == 10
    assert result["arrange"] == 0
    assert result["product"] == 0
    assert result["factorial_ratio"] is None

    # k > n -> 0
    result = choose_arrange_breakdown(3, 5, 2)
    assert result["choose"] == 0
    assert result["product"] == 0

    with pytest.raises(ValueError):
        choose_arrange_breakdown(-1, 2, 2)


def test_circular_permutation_count():
    from discrete_tools import circular_permutation_count

    # rotations identical, left/right distinguished -> (n-1)!
    result = circular_permutation_count(5, distinguish_left_right=True, rotations_identical=True)
    assert result["value"] == 24  # 4!
    assert result["formula"] == "(n-1)!"
    assert "Rotations identical, left/right distinguished" in result["convention"]

    # rotations identical, left/right NOT distinguished -> (n-1)!/2
    result = circular_permutation_count(5, distinguish_left_right=False, rotations_identical=True)
    assert result["value"] == 12  # 4!/2
    assert result["formula"] == "(n-1)!/2"
    assert "reflections also identical" in result["convention"]

    # rotations NOT identical -> n!
    result = circular_permutation_count(5, distinguish_left_right=True, rotations_identical=False)
    assert result["value"] == 120  # 5!
    assert result["formula"] == "n!"
    assert "Seats are fixed/labeled" in result["convention"]

    # n=1
    result = circular_permutation_count(1)
    assert result["value"] == 1

    # n=0
    result = circular_permutation_count(0)
    assert result["value"] == 1

    # n=2 edge cases
    result = circular_permutation_count(2, distinguish_left_right=False, rotations_identical=True)
    assert result["value"] == 1

    with pytest.raises(ValueError):
        circular_permutation_count(-1)


def test_surjection_count():
    from discrete_tools import surjection_count

    # n=3, k=2: 2! * S(3,2) = 2 * 3 = 6
    result = surjection_count(3, 2)
    assert result["inclusion_exclusion"] == 6
    assert result["stirling_sum"] == 6
    assert result["value"] == 6
    assert result["agrees"] is True

    # n=4, k=2: 2! * S(4,2) = 2 * 7 = 14
    result = surjection_count(4, 2)
    assert result["value"] == 14
    assert result["agrees"] is True

    # k > n -> 0
    result = surjection_count(2, 5)
    assert result["value"] == 0
    assert result["agrees"] is True

    # k = 0
    result = surjection_count(0, 0)
    assert result["value"] == 1
    result = surjection_count(3, 0)
    assert result["value"] == 0

    with pytest.raises(ValueError):
        surjection_count(-1, 2)


def test_derangement_count():
    from discrete_tools import derangement_count

    # D(4) = 9
    result = derangement_count(4)
    assert result["inclusion_exclusion"] == 9
    assert result["recursive"] == 9
    assert result["value"] == 9
    assert result["agrees"] is True

    # D(5) = 44
    result = derangement_count(5)
    assert result["value"] == 44

    # D(0) = 1
    result = derangement_count(0)
    assert result["value"] == 1

    # D(1) = 0
    result = derangement_count(1)
    assert result["value"] == 0

    with pytest.raises(ValueError):
        derangement_count(-1)


def test_binomial_example_table():
    from discrete_tools import binomial_example_table

    table = binomial_example_table([0, 1, 2, 3, 4, 5])
    assert len(table) == 6

    # Check n=4
    row4 = next(r for r in table if r["n"] == 4)
    assert row4["n"] == 4
    assert row4["binom_row"] == "1 4 6 4 1"
    assert row4["n_factorial"] == 24
    assert row4["derangements"] == 9
    assert row4["partitions"] == 5  # p(4) = 5
    assert row4["multiset_coefficient"] == 10  # C(5,2)
    assert row4["circular"] == 6  # (4-1)!
    assert row4["surjections_to_2"] == 14  # 2^4 - 2
    assert row4["agrees"] is True

    # Check all agree
    for row in table:
        assert row["agrees"] is True


def test_binom_sanity_check():
    from discrete_tools import binom_sanity_check

    # Normal case
    result = binom_sanity_check(10, 3)
    assert result["iterative_product"] == 120
    assert result["math_comb"] == 120
    assert result["factorial_ratio"] == 120
    assert result["agrees"] is True

    # Edge k=0
    result = binom_sanity_check(5, 0)
    assert result["iterative_product"] == 1
    assert result["math_comb"] == 1
    assert result["factorial_ratio"] == 1
    assert result["agrees"] is True

    # Edge k=n
    result = binom_sanity_check(5, 5)
    assert result["iterative_product"] == 1
    assert result["math_comb"] == 1
    assert result["factorial_ratio"] == 1
    assert result["agrees"] is True

    # k > n -> 0
    result = binom_sanity_check(5, 6)
    assert result["iterative_product"] == 0
    assert result["math_comb"] == 0
    assert result["factorial_ratio"] == 0
    assert result["agrees"] is True

    # k < 0 -> 0
    result = binom_sanity_check(5, -1)
    assert result["iterative_product"] == 0
    assert result["agrees"] is True

    with pytest.raises(ValueError):
        binom_sanity_check(-1, 2)


def test_binomial_coefficient_series():
    from discrete_tools import binomial_coefficient_series

    result = binomial_coefficient_series(4)
    assert result == {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}

    result = binomial_coefficient_series(0)
    assert result == {0: 1}

    with pytest.raises(ValueError):
        binomial_coefficient_series(-1)


def test_mod_inverse_defined_once():
    import inspect

    import discrete_tools

    source = inspect.getsource(discrete_tools)
    assert source.count("def mod_inverse(") == 1


def test_mod_inverse_brief_values():
    assert mod_inverse(3, 8) == 3    # 3*3 = 9 ≡ 1 mod 8
    assert mod_inverse(5, 8) == 5    # 5*5 = 25 ≡ 1 mod 8
    assert mod_inverse(2, 5) == 3    # 2*3 = 6 ≡ 1 mod 5


def test_mod_inverse_nonexistent_for_non_coprime():
    assert mod_inverse(4, 8) is None   # gcd(4, 8) = 4
    assert mod_inverse(6, 9) is None   # gcd(6, 9) = 3


def test_classify_relation_covering_hasse_edges():
    S = {"a", "b", "c", "d"}
    R = {("a", "b"), ("b", "c"), ("c", "d")}
    c = classify_relation(S, R)
    assert "Hasse / covering relation" in c["classification"]
    assert not c["reflexive"]


def test_classify_relation_partial_order_not_total():
    S = {"a", "b", "c", "d"}
    R = {("a", "a"), ("b", "b"), ("c", "c"), ("d", "d"), ("d", "c")}
    c = classify_relation(S, R)
    assert "Partial order" in c["classification"]
    assert "Total order" not in c["classification"]
    assert c["reflexive"] and c["antisymmetric"] and c["transitive"]


def test_classify_relation_total_order():
    S = {"a", "b", "c"}
    R = {
        ("a", "a"), ("b", "b"), ("c", "c"),
        ("a", "b"), ("a", "c"), ("b", "c"),
    }
    c = classify_relation(S, R)
    # On a finite set every total order is a well order.
    assert "Well order" in c["classification"]
    assert all((a, b) in R or (b, a) in R for a in S for b in S)


def test_classify_relation_not_transitive_none():
    S = {"a", "b", "c"}
    R = {("a", "a"), ("b", "b"), ("c", "c"), ("a", "b"), ("b", "c")}
    c = classify_relation(S, R)
    assert "None of the above" in c["classification"]


# ---------------------------------------------------------------------------
# Counting calculators
# ---------------------------------------------------------------------------


def test_permutations_count_r():
    assert permutations_count_r(5, 2) == 20
    assert permutations_count_r(4, 4) == 24
    assert permutations_count_r(5, 0) == 1
    assert permutations_count_r(0, 0) == 1

    with pytest.raises(ValueError):
        permutations_count_r(3, 5)  # r > n
    with pytest.raises(ValueError):
        permutations_count_r(-1, 2)


def test_stars_and_bars():
    # x1+x2+x3 = 5 -> C(5+3-1, 3-1) = C(7,2) = 21
    assert stars_and_bars(5, 3) == 21
    # n=0 -> C(k-1, k-1) = 1
    assert stars_and_bars(0, 3) == 1
    # k=1 -> C(n, 0) = 1
    assert stars_and_bars(5, 1) == 1

    with pytest.raises(ValueError):
        stars_and_bars(-1, 3)
    with pytest.raises(ValueError):
        stars_and_bars(5, 0)


def test_stars_and_bars_positive():
    # x1+x2+x3 = 5, all positive -> C(4, 2) = 6
    assert stars_and_bars_positive(5, 3) == 6
    # n < k -> impossible -> 0
    assert stars_and_bars_positive(2, 5) == 0
    # n == k -> exactly 1 solution (all 1s)
    assert stars_and_bars_positive(3, 3) == 1

    with pytest.raises(ValueError):
        stars_and_bars_positive(-1, 3)
    with pytest.raises(ValueError):
        stars_and_bars_positive(5, 0)


def test_multinomial_coefficient():
    # 6! / (2!*2!*2!) = 720/8 = 90
    assert multinomial_coefficient(6, (2, 2, 2)) == 90
    # 7! / (3!*3!*1!) = 5040/36 = 140
    assert multinomial_coefficient(7, (3, 3, 1)) == 140

    with pytest.raises(ValueError):
        multinomial_coefficient(5, (2, 2))  # parts don't sum to n
    with pytest.raises(ValueError):
        multinomial_coefficient(-1, (1,))


def test_permutations_with_repetition():
    # 11! / (1!*4!*4!*2!) = 39916800 / 1152 = 34650
    assert permutations_with_repetition((1, 4, 4, 2)) == 34650
    # All same: n! / n! = 1
    assert permutations_with_repetition((5,)) == 1
    # Empty: 0! = 1
    assert permutations_with_repetition(()) == 1

    with pytest.raises(ValueError):
        permutations_with_repetition((1, -1))


def test_pigeonhole_min_boxes():
    # 2 share birthday among 365 days: 365+1 = 366
    assert pigeonhole_min_boxes(365, 2) == 366
    # 3 share birthday: 2*365+1 = 731
    assert pigeonhole_min_boxes(365, 3) == 731
    # 2 of same suit among 4 suits: 4+1 = 5
    assert pigeonhole_min_boxes(4, 2) == 5
    # min_share=3, holes=10: 2*10+1 = 21
    assert pigeonhole_min_boxes(10, 3) == 21

    with pytest.raises(ValueError):
        pigeonhole_min_boxes(0, 2)
    with pytest.raises(ValueError):
        pigeonhole_min_boxes(5, 0)


# ---------------------------------------------------------------------------
# Graph calculators
# ---------------------------------------------------------------------------


def test_complete_graph():
    verts, edges = complete_graph(5)
    assert verts == [0, 1, 2, 3, 4]
    assert len(edges) == 10  # C(5,2)
    assert (0, 1) in edges
    assert (3, 4) in edges

    verts1, edges1 = complete_graph(1)
    assert verts1 == [0]
    assert edges1 == []

    with pytest.raises(ValueError):
        complete_graph(0)


def test_cycle_graph():
    cv, ce = cycle_graph(5)
    assert cv == [0, 1, 2, 3, 4]
    assert len(ce) == 5
    assert (0, 1) in ce
    assert (4, 0) in ce

    with pytest.raises(ValueError):
        cycle_graph(2)


def test_complement_graph():
    # Complement of K_5 has 0 edges
    verts, edges = complete_graph(5)
    comp = complement_graph(verts, edges)
    assert comp == []

    # Complement of C_5 is also C_5 (5 edges)
    cv, ce = cycle_graph(5)
    comp = complement_graph(cv, ce)
    assert len(comp) == 5


def test_is_connected():
    assert is_connected([], []) is True
    assert is_connected([1], []) is True
    verts, edges = complete_graph(4)
    assert is_connected(verts, edges) is True

    # Disconnected: two isolated vertices
    assert is_connected([1, 2], []) is False


def test_degree_sequence():
    verts, edges = complete_graph(3)
    deg = degree_sequence(verts, edges)
    assert deg == {0: 2, 1: 2, 2: 2}

    cv, ce = cycle_graph(4)
    deg = degree_sequence(cv, ce)
    assert all(d == 2 for d in deg.values())


def test_eulerian_type():
    # C_5: all degree 2, connected -> Eulerian circuit
    cv, ce = cycle_graph(5)
    assert eulerian_type(cv, ce) == "Eulerian circuit"

    # Path 0-1-2: degrees [1,2,1], 2 odd -> Eulerian trail
    assert eulerian_type([0, 1, 2], [(0, 1), (1, 2)]) == "Eulerian trail"

    # Disconnected graph -> Not Eulerian
    assert eulerian_type([1, 2], []) == "Not Eulerian"


def test_handshake_lemma_holds():
    verts, edges = complete_graph(4)
    assert handshake_lemma_holds(edges) is True
    cv, ce = cycle_graph(5)
    assert handshake_lemma_holds(ce) is True


# ---------------------------------------------------------------------------
# Inclusion-exclusion calculators
# ---------------------------------------------------------------------------


def test_inclusion_exclusion_union():
    A = {1, 2, 3}
    B = {2, 3, 4}
    C = {3, 4, 5}
    # |A U B U C| = |{1,2,3,4,5}| = 5
    assert inclusion_exclusion_union([A, B, C]) == 5
    assert inclusion_exclusion_union([]) == 0


def test_onto_functions_count():
    # onto_functions_count(5, 3) = 3^5 - C(3,1)2^5 + C(3,2)1^5 = 243-96+3 = 150
    assert onto_functions_count(5, 3) == 150
    # onto_functions_count(4, 3) = 3^4 - C(3,1)2^4 + C(3,2)1^4 = 81-48+3 = 36
    assert onto_functions_count(4, 3) == 36
    # k > n -> 0
    assert onto_functions_count(2, 5) == 0
    # empty domain, non-empty codomain -> 0
    assert onto_functions_count(0, 3) == 0

    with pytest.raises(ValueError):
        onto_functions_count(3, 0)
    with pytest.raises(ValueError):
        onto_functions_count(-1, 2)


def test_derangements_inclusion_exclusion():
    assert derangements_inclusion_exclusion(6) == 265
    assert derangements_inclusion_exclusion(5) == 44
    assert derangements_inclusion_exclusion(0) == 1
    assert derangements_inclusion_exclusion(1) == 0

    with pytest.raises(ValueError):
        derangements_inclusion_exclusion(-1)


# ---------------------------------------------------------------------------
# Induction and recursion calculators
# ---------------------------------------------------------------------------


def test_verify_identity():
    # sum(k*k!) = (n+1)! - 1
    lhs = lambda n: sum(k * __import__("math").factorial(k) for k in range(n + 1))
    rhs = lambda n: __import__("math").factorial(n + 1) - 1
    assert verify_identity(lhs, rhs, 30) is True

    # False identity: n^2 != n+n for n>=2
    assert verify_identity(lambda n: n * n, lambda n: n + n, 10) is False

    with pytest.raises(ValueError):
        verify_identity(lambda n: n, lambda n: n, -1)


def test_summation_identity_check():
    # sum(k) = n(n+1)/2
    assert summation_identity_check(
        lambda k: k, lambda n: n * (n + 1) // 2, 50
    ) is True
    # sum(k^2) = n(n+1)(2n+1)/6
    assert summation_identity_check(
        lambda k: k * k, lambda n: n * (n + 1) * (2 * n + 1) // 6, 50
    ) is True

    with pytest.raises(ValueError):
        summation_identity_check(lambda k: k, lambda n: n, -1)


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(3) == 2
    assert fibonacci(10) == 55
    assert [fibonacci(i) for i in range(11)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

    with pytest.raises(ValueError):
        fibonacci(-1)


def test_linear_recurrence():
    # a_n = 3a_{n-1} - 2a_{n-2}, a_0=1, a_1=2 -> a_n = 2^n
    for i in range(9):
        assert linear_recurrence(i, (1, 2), (3, -2)) == 2 ** i

    # a_n = a_{n-1} + 2a_{n-2}, a_0=1, a_1=1
    vals = [linear_recurrence(i, (1, 1), (1, 2)) for i in range(9)]
    assert vals == [1, 1, 3, 5, 11, 21, 43, 85, 171]

    with pytest.raises(ValueError):
        linear_recurrence(-1, (0, 1), (1, 1))


# ---------------------------------------------------------------------------
# Logic calculators
# ---------------------------------------------------------------------------


def test_truth_table_logic():
    table = truth_table_logic("(p => q) <=> (not p or q)")
    assert len(table) == 4
    assert all(row["result"] is True for row in table)  # tautology

    table = truth_table_logic("p and not p")
    assert len(table) == 2
    assert all(row["result"] is False for row in table)  # contradiction

    with pytest.raises(ValueError):
        truth_table_logic("p & q")  # & not supported


def test_is_contradiction():
    assert is_contradiction("p and not p") is True
    assert is_contradiction("p <=> q") is False


def test_is_contingency():
    assert is_contingency("p <=> q") is True
    assert is_contingency("p or not p") is False  # tautology
    assert is_contingency("p and not p") is False  # contradiction


def test_logical_equivalence():
    assert logical_equivalence("not (p and q)", "not p or not q") is True  # De Morgan
    assert logical_equivalence("(p => q)", "(not q => not p)") is True  # contrapositive
    assert logical_equivalence("p", "q") is False


def test_valid_argument():
    # Modus ponens: [p, p=>q] |= q
    assert valid_argument(["p", "p => q"], "q") is True
    # Affirming the consequent: [p=>q, q] |= p is invalid
    assert valid_argument(["p => q", "q"], "p") is False
    # Modus tollens: [p=>q, not q] |= not p
    assert valid_argument(["p => q", "not q"], "not p") is True
    # Disjunctive syllogism: [p or q, not p] |= q
    assert valid_argument(["p or q", "not p"], "q") is True


# ---------------------------------------------------------------------------
# Number theory calculators
# ---------------------------------------------------------------------------


def test_prime_factorization():
    assert prime_factorization(360) == {2: 3, 3: 2, 5: 1}
    assert prime_factorization(840) == {2: 3, 3: 1, 5: 1, 7: 1}
    assert prime_factorization(13) == {13: 1}
    assert prime_factorization(1) == {}

    with pytest.raises(ValueError):
        prime_factorization(0)


def test_euler_totient():
    assert euler_totient(7) == 6
    assert euler_totient(100) == 40
    assert euler_totient(13) == 12
    assert euler_totient(1) == 1

    # Product formula check for 360 = 2^3 * 3^2 * 5
    phi = 360
    for p in prime_factorization(360):
        phi = phi // p * (p - 1)
    assert euler_totient(360) == phi

    with pytest.raises(ValueError):
        euler_totient(0)


# ---------------------------------------------------------------------------
# Polynomial calculators
# ---------------------------------------------------------------------------


def test_polynomial_divide():
    f = x**3 - 2 * x**2 + 4 * x - 8
    g = x - 2
    q, r = polynomial_divide(f, g)
    assert sp.simplify(q * g + r - f) == 0
    assert r == 0

    f1 = x**3 - 3 * x + 2
    g1 = x - 1
    q1, r1 = polynomial_divide(f1, g1)
    assert sp.simplify(q1 * g1 + r1 - f1) == 0


def test_polynomial_roots():
    assert polynomial_roots(x**2 - 2 * x + 1) == {1: 2}
    roots = polynomial_roots(x**3 - 2 * x**2 + 4 * x - 8)
    assert 2 in roots  # x=2 is a root


def test_remainder_theorem():
    f = x**3 - 2 * x**2 + 4 * x - 8
    assert remainder_theorem(f, 2) == 0  # f(2) = 0
    assert remainder_theorem(x**2 + 1, 0) == 1


def test_factor_theorem_check():
    f = x**3 - 2 * x**2 + 4 * x - 8
    assert factor_theorem_check(f, 2) is True  # (x-2) divides f
    assert factor_theorem_check(f, 1) is False  # (x-1) does not divide f
    assert factor_theorem_check(x - 1, 1) is True


def test_lagrange_interpolation():
    # Points on y = x^2
    interp = lagrange_interpolation([(1, 1), (2, 4), (3, 9)])
    assert sp.simplify(interp - x**2) == 0

    # Points (0,1), (1,3), (2,7) -> x^2 + x + 1
    interp = lagrange_interpolation([(0, 1), (1, 3), (2, 7)])
    assert sp.simplify(interp - (x**2 + x + 1)) == 0

    # Repeated x-coordinates raise ValueError
    with pytest.raises(ValueError):
        lagrange_interpolation([(1, 2), (1, 3)])


# ---------------------------------------------------------------------------
# Relations calculators
# ---------------------------------------------------------------------------


def test_relation_matrix():
    S = [1, 2, 3, 4]
    R = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 1)}
    M = relation_matrix(S, R)
    assert M == [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]


def test_reflexive_closure():
    S = {1, 2, 3, 4}
    R2 = {(1, 2), (2, 3)}
    closure = reflexive_closure(S, R2)
    assert (1, 1) in closure
    assert (2, 2) in closure
    assert (3, 3) in closure
    assert (4, 4) in closure
    assert (1, 2) in closure
    assert (2, 3) in closure


def test_symmetric_closure():
    S = {1, 2, 3, 4}
    R2 = {(1, 2), (2, 3)}
    closure = symmetric_closure(S, R2)
    assert (1, 2) in closure
    assert (2, 1) in closure
    assert (2, 3) in closure
    assert (3, 2) in closure


def test_transitive_closure():
    S = {1, 2, 3, 4}
    R4 = {(1, 2), (2, 3), (3, 4)}
    tc = transitive_closure(S, R4)
    assert (1, 2) in tc
    assert (2, 3) in tc
    assert (3, 4) in tc
    assert (1, 3) in tc
    assert (1, 4) in tc
    assert (2, 4) in tc


def test_equivalence_classes():
    S = {1, 2, 3, 4}
    R = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 1), (2, 3), (3, 2), (1, 3), (3, 1)}
    classes = equivalence_classes(S, R)
    # {1,2,3} and {4}
    assert len(classes) == 2
    class_sizes = sorted(len(c) for c in classes)
    assert class_sizes == [1, 3]


def test_hasse_edges():
    S = {1, 2, 3, 4}
    R = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4)}
    edges = hasse_edges(S, R)
    # (1,4) is not a cover because 1<2<4 and 1<3<4
    assert (1, 4) not in edges
    assert (1, 2) in edges
    assert (1, 3) in edges
    assert (2, 4) in edges
    assert (3, 4) in edges

    # Not a partial order -> empty
    assert hasse_edges({1, 2}, {(1, 2), (2, 1)}) == []


# ---------------------------------------------------------------------------
# Sets and functions calculators
# ---------------------------------------------------------------------------


def test_power_set():
    ps = power_set(["a", "b", "c"])
    assert len(ps) == 8
    assert frozenset() in ps
    assert frozenset(["a", "b", "c"]) in ps


def test_cartesian_product():
    A = {1, 2}
    B = {"x", "y"}
    prod = cartesian_product(A, B)
    assert prod == {(1, "x"), (1, "y"), (2, "x"), (2, "y")}
    assert len(prod) == 4


def test_image_of():
    domain = range(-5, 6)
    f = lambda t: t * t
    assert image_of(domain, f) == {0, 1, 4, 9, 16, 25}


def test_preimage_of():
    domain = range(-5, 6)
    f = lambda t: t * t
    assert preimage_of(domain, f, 4) == {-2, 2}
    assert preimage_of(domain, f, 100) == set()


def test_compose_functions():
    f = lambda t: t * t
    g = lambda u: u + 3
    h = compose_functions(f, g)
    assert h(2) == 25  # f(g(2)) = f(5) = 25


# ---------------------------------------------------------------------------
# Binomial theorem calculators
# ---------------------------------------------------------------------------


def test_binomial_expansion_terms():
    terms = binomial_expansion_terms(4)
    assert len(terms) == 5
    assert terms[0] == {"k": 0, "x_power": 4, "y_power": 0, "coefficient": 1}
    assert terms[2] == {"k": 2, "x_power": 2, "y_power": 2, "coefficient": 6}
    assert sum(t["coefficient"] for t in terms) == 16  # 2^4

    # With coefficients: (2x - 3y)^4
    terms = binomial_expansion_terms(4, 2, -3)
    assert terms[0]["coefficient"] == 1 * 2**4  # 16

    with pytest.raises(ValueError):
        binomial_expansion_terms(-1)


def test_binomial_term_coefficient():
    # Coeff of x^15 y^20 in (2x^3 - y^4)^10: k=5, C(10,5)*2^5*(-1)^5 = -8064
    coeff = binomial_term_coefficient(3, 4, 10, 15, 20, 2, -1)
    assert coeff == -8064

    # Coeff of x^3 y^5 in (x + 2y)^8: k=3, C(8,3)*1^3*2^5 = 56*32 = 1792
    coeff = binomial_term_coefficient(1, 1, 8, 3, 5, 1, 2)
    assert coeff == 1792

    # Out of range
    coeff = binomial_term_coefficient(1, 1, 2, 3, 0, 1, 1)
    assert coeff == 0


def test_binomial_theorem_check():
    assert binomial_theorem_check(10) is True
    assert binomial_theorem_check(0) is True

    with pytest.raises(ValueError):
        binomial_theorem_check(-1)


def test_pascal_row():
    assert pascal_row(0) == [1]
    assert pascal_row(1) == [1, 1]
    assert pascal_row(4) == [1, 4, 6, 4, 1]
    assert pascal_row(10) == [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1]

    with pytest.raises(ValueError):
        pascal_row(-1)


# ---------------------------------------------------------------------------
# Congruence calculators
# ---------------------------------------------------------------------------


def test_linear_congruence_steps():
    s = linear_congruence_steps(2, 6, 8)
    assert s["gcd"] == 2
    assert s["solvable"] is True
    assert s["solutions"] == [3, 7]  # 2x ≡ 6 (mod 8) -> x ≡ 3 (mod 4)

    s = linear_congruence_steps(2, 5, 8)
    assert s["gcd"] == 2
    assert s["solvable"] is False  # 2 does not divide 5
    assert s["solutions"] == []

    with pytest.raises(ValueError):
        linear_congruence_steps(2, 3, 0)


def test_crt_general():
    # x ≡ 1 (mod 4), x ≡ 3 (mod 6) -> x ≡ 7 (mod 12)? Let's check: 7%4=3, no.
    # Actually: x ≡ 1 (mod 4), x ≡ 3 (mod 6). gcd(4,6)=2, (3-1)%2=0 -> solvable.
    # x = 1 + 4t. 1+4t ≡ 3 (mod 6) -> 4t ≡ 2 (mod 6) -> 2t ≡ 1 (mod 3) -> t ≡ 2 (mod 3)
    # x = 1 + 4*2 = 9. Check: 9%4=1, 9%6=3. ✓
    result = crt_general([[1, 4], [3, 6]])
    assert result is not None
    x, M = result
    assert x % 4 == 1
    assert x % 6 == 3

    # Inconsistent: x ≡ 1 (mod 4), x ≡ 3 (mod 4)
    result = crt_general([[1, 4], [3, 4]])
    assert result is None


def test_mod_power():
    assert mod_power(3, 100, 7) == 4  # 3^6 ≡ 1 mod 7, 3^100 ≡ 3^4 ≡ 4 mod 7
    assert mod_power(5, 0, 7) == 1
    assert mod_power(2, 10, 1000) == 24  # 1024 mod 1000 = 24

    with pytest.raises(ValueError):
        mod_power(2, 3, 0)



