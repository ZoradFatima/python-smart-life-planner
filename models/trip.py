
from dataclasses import dataclass, asdict
@dataclass
class TripPlan:
    destination: str
    departure_city: str
    travellers: int
    days: int
    nights: int
    budget: float
    travel_category: str
    transportation: str
    accommodation: str
    costs: dict
    total: float
    per_person: float
    status: str
    itinerary: list
    confirmed: bool = False
    def to_dict(self): return asdict(self)
