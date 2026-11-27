
from services.feasibility_checker import TripFeasibilityChecker
import pytest
@pytest.mark.parametrize("cost,budget,status",[(99,100,"Within Budget"),(100,100,"Exactly Within Budget"),(101,100,"Over Budget")])
def test_budget_boundaries(cost,budget,status): assert TripFeasibilityChecker().check(cost,budget)==status
def test_shortage(): assert TripFeasibilityChecker().shortage(101,100)==1
