
from dataclasses import dataclass
@dataclass
class Expense:
    expense_id: str
    category: str
    description: str
    amount: float
    date: str
