
import json
from pathlib import Path
from math import ceil
from models.destination import Destination
from models.trip import TripPlan
from services.trip_calculator import TripCostCalculator
from services.feasibility_checker import TripFeasibilityChecker
from utils.validators import positive_number, positive_int, MAX_TRAVELLERS, MAX_DAYS
class TripPlanner:
    def __init__(self, destination_file="data/destinations.json"):
        self.destination_file = Path(destination_file)
        self.calculator = TripCostCalculator()
        self.checker = TripFeasibilityChecker()
    def destinations(self):
        with self.destination_file.open(encoding="utf-8") as f: raw=json.load(f)
        return [Destination.from_dict(d) for d in raw.get("destinations", [])]
    def build(self, budget, travellers, destination, departure_city, days, nights, category="Budget", transport="Bus", accommodation="Guest House"):
        budget=positive_number(budget,"Budget")
        travellers=positive_int(travellers,"Travellers",maximum=MAX_TRAVELLERS)
        days=positive_int(days,"Days",maximum=MAX_DAYS)
        nights=positive_int(nights,"Nights",allow_zero=True,maximum=MAX_DAYS)
        if nights > days: raise ValueError("Nights cannot be greater than days.")
        if not str(departure_city).strip(): raise ValueError("Departure city is required.")
        matches=[d for d in self.destinations() if d.name.lower()==str(destination).strip().lower()]
        if not matches: raise ValueError("Unknown destination.")
        dest=matches[0]
        costs,total=self.calculator.calculate(dest,travellers,days,nights,transport,accommodation)
        status=self.checker.check(total,budget)
        itinerary=[]
        for day in range(1, days+1):
            if day==1: activity=f"Depart {departure_city}; travel to {dest.name}; check in if staying overnight."
            elif day==days: activity=f"Local sightseeing in {dest.name}; return journey to {departure_city}."
            else: activity=f"Explore {dest.name}: sightseeing and planned activities."
            itinerary.append({"day":day,"activity":activity})
        return TripPlan(dest.name,str(departure_city).strip(),travellers,days,nights,budget,category,transport,accommodation,costs,total,round(total/travellers,2),status,itinerary)
    def alternatives(self, plan):
        result=[]
        # Budget increase is exact; each alternative is recalculated and only feasible options are returned.
        result.append({"kind":"Increase budget","required_budget":plan.total,"additional":max(0,round(plan.total-plan.budget,2))})
        if plan.travellers>1:
            for count in range(plan.travellers-1,0,-1):
                candidate=self.build(plan.budget,count,plan.destination,plan.departure_city,plan.days,plan.nights,plan.travel_category,plan.transportation,plan.accommodation)
                if candidate.total<=plan.budget:
                    result.append({"kind":"Reduce travellers","travellers":count,"plan":candidate}); break
        for days in range(plan.days-1,0,-1):
            nights=min(plan.nights,days)
            candidate=self.build(plan.budget,plan.travellers,plan.destination,plan.departure_city,days,nights,plan.travel_category,plan.transportation,plan.accommodation)
            if candidate.total<=plan.budget:
                result.append({"kind":"Reduce duration","days":days,"nights":nights,"plan":candidate}); break
        for dest in self.destinations():
            if dest.name==plan.destination: continue
            candidate=self.build(plan.budget,plan.travellers,dest.name,plan.departure_city,plan.days,plan.nights,plan.travel_category,
                                 plan.transportation if plan.transportation in dest.transport_categories else dest.transport_categories[0],
                                 plan.accommodation if plan.accommodation in dest.accommodation_categories else dest.accommodation_categories[0])
            if candidate.total<=plan.budget:
                result.append({"kind":"Change destination","destination":dest.name,"plan":candidate})
        return result
    def modify(self, current, changes, confirm=False):
        data={"budget":current.budget,"travellers":current.travellers,"destination":current.destination,"departure_city":current.departure_city,
              "days":current.days,"nights":current.nights,"category":current.travel_category,"transport":current.transportation,"accommodation":current.accommodation}
        data.update(changes)
        draft=self.build(**data)
        if confirm: draft.confirmed=True
        return draft
