
from utils.calculations import trip_cost
class TripCostCalculator:
    def calculate(self, destination, travellers, days, nights, transport="Bus", accommodation="Guest House"):
        if not destination: raise ValueError("Destination cost data is missing.")
        if transport not in destination.transport_categories: raise ValueError("Unsupported transportation preference.")
        if accommodation not in destination.accommodation_categories: raise ValueError("Unsupported accommodation preference.")
        return trip_cost(destination, travellers, days, nights, transport, accommodation)
