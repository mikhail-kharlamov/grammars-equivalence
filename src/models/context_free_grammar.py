from dataclasses import dataclass


@dataclass
class ContextFreeGrammar:
    terminals: tuple[str, ...]
    nonterminals: tuple[str, ...]
    start_symbol: str
    arrows: dict[str, list[tuple[str, ...]]]
