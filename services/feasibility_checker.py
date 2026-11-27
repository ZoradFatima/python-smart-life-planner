
class TripFeasibilityChecker:
    def check(self, total, budget):
        if total < budget: return "Within Budget"
        if total == budget: return "Exactly Within Budget"
        return "Over Budget"
    def shortage(self, total, budget): return max(0, round(total-budget, 2))
