
from services.trip_planner import TripPlanner
from services.trip_optimizer import TripOptimizer
def test_alternatives_only_feasible():
    planner=TripPlanner()
    plan=planner.build(10000,4,"Hunza","Lahore",4,3)
    alternatives=planner.alternatives(plan)
    for a in alternatives:
        if "plan" in a: assert a["plan"].total<=a["plan"].budget
def test_optimizer_excludes_overbudget():
    p=TripPlanner(); a=p.build(100000,1,"Lahore","X",1,0); b=p.build(1,4,"Hunza","X",4,3)
    assert TripOptimizer().rank([a,b])==[a]
