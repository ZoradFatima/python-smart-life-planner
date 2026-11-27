
class TripOptimizer:
    def rank(self, plans):
        feasible=[p for p in plans if p.total<=p.budget]
        return sorted(feasible,key=lambda p:(p.total, -p.travellers, -p.days, p.budget-p.total))
