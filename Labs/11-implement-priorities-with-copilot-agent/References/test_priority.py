import pytest
from pydantic import ValidationError
from models import Order
from service import queue

@pytest.mark.parametrize("level,expected", [
    ("Low","standard"),("Medium","standard"),("High","urgent"),("Critical","urgent")])
def test_queue(level,expected):
    assert queue(Order(title="Lift",priority=level)) == expected

def test_default_and_invalid():
    assert Order(title="Lift").priority == "Medium"
    with pytest.raises(ValidationError):
        Order(title="Lift",priority="Emergency")
