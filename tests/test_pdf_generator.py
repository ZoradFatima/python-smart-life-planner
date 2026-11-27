
import pytest
from services.trip_planner import TripPlanner
from pdf.pdf_generator import PDFReportGenerator
def test_trip_pdf_requires_confirmation(tmp_path):
    plan=TripPlanner().build(100000,2,"Lahore","Sahiwal",2,1)
    with pytest.raises(ValueError): PDFReportGenerator(reports_dir=tmp_path).trip(plan,confirmed=False)
def test_confirmed_trip_pdf_created(tmp_path):
    plan=TripPlanner().build(100000,2,"Lahore","Sahiwal",2,1); plan.confirmed=True
    path=PDFReportGenerator(reports_dir=tmp_path).trip(plan,confirmed=True)
    assert path.exists() and path.stat().st_size>0
