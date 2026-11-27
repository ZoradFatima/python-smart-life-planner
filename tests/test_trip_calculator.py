
from models.destination import Destination
from services.trip_calculator import TripCostCalculator
def sample(): return Destination("X","R","Mountains",100,200,50,30,10,2,["Bus"],["Hotel"])
def test_trip_cost_room_rounding_and_zero_nights():
    costs,total=TripCostCalculator().calculate(sample(),3,2,0,"Bus","Hotel")
    assert costs["rooms"]==2 and costs["accommodation"]==0
    assert costs["transportation"]==300 and costs["food"]==300
    assert total==792
