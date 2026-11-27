
import pytest
from services.budget_manager import MonthlyBudgetManager
def make():
    m=MonthlyBudgetManager(); b=m.create("2026-11","Personal Finance",10000); m.add_category(b,"Food",3000); return m,b
def test_expense_summary_and_savings():
    m,b=make(); m.add_expense(b,"e1","Food","Groceries",2500,"2026-11-01")
    s=m.summary(b); assert s["actual"]==2500 and s["remaining"]==7500 and s["savings_percentage"]==75
def test_duplicate_category_and_id():
    m,b=make()
    with pytest.raises(ValueError): m.add_category(b,"Food")
    m.add_expense(b,"e1","Food","x",1,"date")
    with pytest.raises(ValueError): m.add_expense(b,"e1","Food","x",1,"date")
def test_nonexistent_expense():
    m,b=make()
    with pytest.raises(ValueError): m.delete_expense(b,"missing")
def test_overspend_detected():
    m,b=make(); m.add_expense(b,"e1","Food","x",3500,"date")
    assert m.summary(b)["overspending_categories"]["Food"]==500
