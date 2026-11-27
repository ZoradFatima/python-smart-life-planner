
import pytest
from utils.validators import positive_number,positive_int,valid_email,clean_category
@pytest.mark.parametrize("value",[None,"","abc",-1,0])
def test_invalid_positive_numbers(value):
    with pytest.raises(ValueError): positive_number(value,"Budget")
@pytest.mark.parametrize("value",[1,2.0,"3"])
def test_valid_positive_int(value): assert positive_int(value)>0
@pytest.mark.parametrize("email",[ "bad","a@b",""])
def test_invalid_email(email): assert not valid_email(email)
def test_clean_category(): assert clean_category(" Food ")=="Food"
