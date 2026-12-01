class BudgetExceeded(Exception):
    """Raised when a solver exceeds its allowed mathematical probe budget."""


class ProbeBudget:
    def __init__(self, limit: int = 128):
        self.limit = limit
        self.used = 0

    def step(self, count: int = 1) -> None:
        self.used += count
        if self.used > self.limit:
            raise BudgetExceeded(f"Exceeded {self.limit} probes")
