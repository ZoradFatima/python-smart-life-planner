
import pytest
from services.trip_planner import TripPlanner
def test_trip_plan_and_zero_nights(tmp_path):
    p=TripPlanner("data/destinations.json").build(100000,5,"Murree","Lahore",2,0)
    assert p.costs["rooms"]==2 and p.costs["accommodation"]==0
    assert p.total>0 and p.per_person==p.total/5
def test_bad_destination(): 
    with pytest.raises(ValueError): TripPlanner().build(1000,1,"Atlantis","X",1,0)
@pytest.mark.parametrize("days,nights",[(0,0),(2,3),(-1,0)])
def test_bad_duration(days,nights):
    with pytest.raises(ValueError): TripPlanner().build(10000,1,"Lahore","X",days,nights)
def test_modify_does_not_confirm_by_default():
    planner=TripPlanner(); original=planner.build(100000,2,"Lahore","X",3,2)
    draft=planner.modify(original,{"days":2})
    assert not draft.confirmed and draft.days==2 and original.days==3
