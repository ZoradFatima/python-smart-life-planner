
from collections import Counter, defaultdict, deque
from models.budget import Budget
from models.expense import Expense
from utils.validators import positive_number, clean_category
class MonthlyBudgetManager:
    HOME=["Grocery","Electricity","Gas","Water","Internet","Rent","Kitchen supplies","Medical","Transportation","Emergency savings","Other"]
    PERSONAL=["Personal care","Fitness","Health and medical","Shopping","Clothing","Food and restaurants","Transportation","Education","Entertainment","Investments and savings","Other"]
    def __init__(self): self.activity=deque(maxlen=20)
    def create(self, month, budget_type, available):
        if not str(month).strip(): raise ValueError("Budget month is required.")
        if budget_type not in ("Home & Kitchen","Personal Finance"): raise ValueError("Invalid budget type.")
        return Budget(str(month),budget_type,positive_number(available,"Monthly available amount"))
    def add_category(self,budget,category,planned=0):
        category=clean_category(category)
        if category in budget.planned: raise ValueError("Category already exists.")
        budget.planned[category]=positive_number(planned,"Planned amount",allow_zero=True)
    def set_planned(self,budget,category,amount):
        if category not in budget.planned: raise ValueError("Unknown category.")
        budget.planned[category]=positive_number(amount,"Planned amount",allow_zero=True)
    def add_expense(self,budget,expense_id,category,description,amount,date):
        if not str(expense_id).strip(): raise ValueError("Expense ID is required.")
        if any(e["expense_id"]==expense_id for e in budget.expenses): raise ValueError("Duplicate expense ID.")
        if category not in budget.planned: raise ValueError("Unknown category.")
        record=Expense(str(expense_id),category,str(description),positive_number(amount,"Expense",allow_zero=True),str(date))
        budget.expenses.append(record.__dict__)
        self.activity.append(f"Added {expense_id}")
    def update_expense(self,budget,expense_id,**changes):
        for e in budget.expenses:
            if e["expense_id"]==expense_id:
                if "amount" in changes: changes["amount"]=positive_number(changes["amount"],"Expense",allow_zero=True)
                e.update(changes); return
        raise ValueError("Expense ID not found.")
    def delete_expense(self,budget,expense_id):
        before=len(budget.expenses); budget.expenses=[e for e in budget.expenses if e["expense_id"]!=expense_id]
        if len(budget.expenses)==before: raise ValueError("Expense ID not found.")
    def summary(self,budget):
        by_category=defaultdict(float)
        for e in budget.expenses: by_category[e["category"]]+=float(e["amount"])
        actual=round(sum(by_category.values()),2); planned=round(sum(budget.planned.values()),2)
        savings=round(budget.available-actual,2)
        return {"planned":planned,"actual":actual,"remaining":round(budget.available-actual,2),"savings":savings,
                "savings_percentage":round((savings/budget.available)*100,2),"overspending_categories":{c:round(v-budget.planned.get(c,0),2) for c,v in by_category.items() if v>budget.planned.get(c,0)},
                "overall_overspending":max(0,round(actual-budget.available,2)),"unallocated":round(max(0,budget.available-planned),2),
                "category_totals":dict(by_category),"counter":Counter(e["category"] for e in budget.expenses)}
