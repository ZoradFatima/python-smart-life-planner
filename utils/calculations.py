
from math import ceil
EMERGENCY_RATE = 0.10
def trip_cost(destination, travellers, days, nights, transport, accommodation):
    rooms = ceil(travellers / destination.room_capacity)
    transportation = destination.transport_per_person * travellers
    lodging = destination.room_per_night * rooms * nights
    food = destination.food_per_person_day * travellers * days
    activities = destination.activities_per_person * travellers
    miscellaneous = destination.misc_per_person * travellers
    subtotal = transportation + lodging + food + activities + miscellaneous
    emergency = subtotal * EMERGENCY_RATE
    costs = {"transportation": transportation, "accommodation": lodging, "food": food,
             "activities": activities, "miscellaneous": miscellaneous, "emergency": emergency,
             "rooms": rooms}
    total = round(subtotal + emergency, 2)
    return costs, total
def money(amount): return f"PKR {amount:,.2f}"
