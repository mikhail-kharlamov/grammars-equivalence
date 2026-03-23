import numpy as np

from src.grammar_solver import GrammarSolver
from src.models.context_free_grammar import ContextFreeGrammar


class MatrixMethod(GrammarSolver):
    def __init__(self, grammar1: ContextFreeGrammar, grammar2: ContextFreeGrammar) -> None:
        if grammar1.terminals != grammar2.terminals:
            raise ValueError("The two grammars must have the same terminals")

        self.grammar1 = grammar1
        self.grammar2 = grammar2

        self.mu: dict[str, np.ndarray] = {}
        self.X_1: dict[str, np.ndarray] = {}
        self.X_2: dict[str, np.ndarray] = {}

    def solve_grammars(self, threshold: float = 1e-8, d: int = 2, tol: float = 1e-10, max_iter: int = 500) -> bool:
        grammar_1_matrix, grammar_2_matrix = self._build_matricies(d, tol, max_iter)
        diff = np.linalg.norm(grammar_1_matrix - grammar_2_matrix, ord="fro")
        return diff < threshold

    def _build_matricies(self, d: int, tol: float, max_iter) -> tuple[np.ndarray, np.ndarray]:
        self.mu = MatrixMethod._make_random_substitution(set(self.grammar1.terminals), d=d)

        self.X_1, converged_1 = MatrixMethod._calculate_nonterminal_matrices(
            self.grammar1,
            self.mu,
            d=d,
            tol=tol,
            max_iter=max_iter,
        )
        self.X_2, converged_2 = MatrixMethod._calculate_nonterminal_matrices(
            self.grammar2,
            self.mu,
            d=d,
            tol=tol,
            max_iter=max_iter,
        )

        if not converged_1:
            raise RuntimeError("First grammar did not converge")
        if not converged_2:
            raise RuntimeError("Second grammar did not converge")

        grammar_1_matrix = self.X_1[self.grammar1.start_symbol]
        grammar_2_matrix = self.X_2[self.grammar2.start_symbol]

        return grammar_1_matrix, grammar_2_matrix

    @staticmethod
    def _calculate_alternatives_matrix(
        alternatives: list[tuple[str, ...]],
        mu: dict[str, np.ndarray],
        X: dict[str, np.ndarray],
        d: int,
    ) -> np.ndarray:
        total = np.zeros((d, d))

        for sequence in alternatives:
            total += MatrixMethod._eval_sequence(sequence, X, mu, d)

        return total

    @staticmethod
    def _calculate_nonterminal_matrices(
        grammar: ContextFreeGrammar,
        mu: dict[str, np.ndarray],
        d: int = 2,
        tol: float = 1e-10,
        max_iter: int = 500,
    ) -> tuple[dict[str, np.ndarray], bool]:
        X: dict[str, np.ndarray] = {
            nonterminal: np.zeros((d, d))
            for nonterminal in grammar.nonterminals
        }

        for _ in range(max_iter):
            new_X = MatrixMethod._compute_next_state(grammar, X, mu, d)

            delta = max(
                np.linalg.norm(new_X[nt] - X[nt], ord="fro")
                for nt in grammar.nonterminals
            )

            X = new_X

            if delta < tol:
                return X, True

        return X, False

    @staticmethod
    def _compute_next_state(
        grammar: ContextFreeGrammar,
        X: dict[str, np.ndarray],
        mu: dict[str, np.ndarray],
        d: int,
    ) -> dict[str, np.ndarray]:
        new_X: dict[str, np.ndarray] = {}

        for nonterminal, alternatives in grammar.arrows.items():
            total = np.zeros((d, d))

            for sequence in alternatives:
                total += MatrixMethod._eval_sequence(sequence, X, mu, d)

            new_X[nonterminal] = total

        return new_X

    @staticmethod
    def _eval_sequence(
        sequence: tuple[str, ...],
        X: dict[str, np.ndarray],
        mu: dict[str, np.ndarray],
        d: int,
    ) -> np.ndarray:
        identity = np.eye(d)

        if sequence == ("",):
            return identity

        result = identity

        for symbol in sequence:
            if symbol in mu:
                result = result @ mu[symbol]
            elif symbol in X:
                result = result @ X[symbol]
            elif symbol == "":
                result = result @ identity
            else:
                raise ValueError(f"Unknown symbol: {symbol}")

        return result

    @staticmethod
    def _make_random_substitution(
        terminals: set[str],
        d: int = 2,
        scale: float = 0.05,
        rng=None,
    ) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(rng)
        return {
            terminal: rng.uniform(-scale, scale, size=(d, d))
            for terminal in sorted(terminals)
        }
