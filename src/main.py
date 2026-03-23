from src.dataset.smoke_data import SmokeData
from src.models.context_free_grammar import ContextFreeGrammar
from src.matrix_method.algorithm import MatrixMethod


def run_single_experiment(
    grammar1: ContextFreeGrammar,
    grammar2: ContextFreeGrammar,
    trials: int = 10,
    threshold: float = 1e-8,
    d: int = 2,
    tol: float = 1e-10,
    max_iter: int = 500,
) -> None:
    for trial in range(1, trials + 1):
        method = MatrixMethod(grammar1, grammar2)

        try:
            result = method.solve_grammars(threshold=threshold, d=d, tol=tol, max_iter=max_iter)
        except RuntimeError as e:
            print(f"[trial {trial}] solver failed: {e}")
            continue

        if not result:
            print("Result: grammars were distinguished.\n")
            return

    print("Result: no difference detected in tested trials.\n")


def test_non_equivalent_grammars() -> None:
    print("=== Test: non-equivalent grammars ===")
    grammar1, grammar2 = SmokeData.build_diff_grammars()
    run_single_experiment(grammar1, grammar2)


def test_equivalent_grammars() -> None:
    print("=== Test: equivalent grammars (1 nonterminal vs 2 nonterminals) ===")
    grammar1, grammar2 = SmokeData.build_equiv_grammars()
    run_single_experiment(grammar1, grammar2)


def main() -> None:
    test_non_equivalent_grammars()
    test_equivalent_grammars()


if __name__ == "__main__":
    main()
