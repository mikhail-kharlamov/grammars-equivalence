from abc import ABC, abstractmethod


class GrammarSolver(ABC):
    @abstractmethod
    def solve_grammars(self) -> bool:
        ...
