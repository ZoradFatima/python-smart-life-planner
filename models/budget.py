
from dataclasses import dataclass, field, asdict
from models.expense import Expense
@dataclass
class Budget:
    month: str
    budget_type: str
    available: float
    planned: dict = field(default_factory=dict)
    expenses: list = field(default_factory=list)
    def to_dict(self): return asdict(self)
