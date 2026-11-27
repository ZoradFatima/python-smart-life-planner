
from services.report_generator import ReportGenerator
from services.trip_planner import TripPlanner
def test_trip_report_summary():
    plan=TripPlanner().build(100000,1,"Lahore","Sahiwal",1,0)
    assert ReportGenerator().trip_summary(plan)["total"]==plan.total
