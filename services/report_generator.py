
from collections import Counter
class ReportGenerator:
    def trip_summary(self,plan):
        return {"destination":plan.destination,"total":plan.total,"status":plan.status,"costs":plan.costs,"itinerary":plan.itinerary}
    def budget_summary(self,manager,budget): return manager.summary(budget)
