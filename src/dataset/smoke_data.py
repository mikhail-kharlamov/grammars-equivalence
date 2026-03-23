from src.models.context_free_grammar import ContextFreeGrammar


class SmokeData:
    @staticmethod
    def build_equiv_grammars() -> tuple[ContextFreeGrammar, ContextFreeGrammar]:
        return SmokeData._build_equiv_grammar_1(), SmokeData._build_equiv_grammar_2()

    @staticmethod
    def build_diff_grammars() -> tuple[ContextFreeGrammar, ContextFreeGrammar]:
        return SmokeData._build_diff_grammar_1(), SmokeData._build_diff_grammar_2()

    @staticmethod
    def _build_diff_grammar_1() -> ContextFreeGrammar:
        # S -> aS | b
        return ContextFreeGrammar(
            terminals=("a", "b"),
            nonterminals=("S",),
            start_symbol="S",
            arrows={
                "S": [
                    ("a", "S"),
                    ("b",),
                ]
            },
        )

    @staticmethod
    def _build_diff_grammar_2() -> ContextFreeGrammar:
        # S -> aaS | b
        return ContextFreeGrammar(
            terminals=("a", "b"),
            nonterminals=("S",),
            start_symbol="S",
            arrows={
                "S": [
                    ("a", "a", "S"),
                    ("b",),
                ]
            },
        )

    @staticmethod
    def _build_equiv_grammar_1() -> ContextFreeGrammar:
        # S -> aS | b
        return ContextFreeGrammar(
            terminals=("a", "b"),
            nonterminals=("S",),
            start_symbol="S",
            arrows={
                "S": [
                    ("a", "S"),
                    ("b",),
                ]
            },
        )

    @staticmethod
    def _build_equiv_grammar_2() -> ContextFreeGrammar:
        # S -> A
        # A -> aA | b
        return ContextFreeGrammar(
            terminals=("a", "b"),
            nonterminals=("S", "A"),
            start_symbol="S",
            arrows={
                "S": [
                    ("A",),
                ],
                "A": [
                    ("a", "A"),
                    ("b",),
                ],
            },
        )