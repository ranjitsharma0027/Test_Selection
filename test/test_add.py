import pytest
from main import add,divide,main

print("pytest")

@pytest.mark.parametrize("a,b, expected", [
    (6,5,11),(-1,1,0),(0,0,0),(1.5,2.5,4)
])

def test_add(a,b, expected):
    assert add(a,b) == expected

@pytest.mark.parametrize("a,b, expected", [
    (10,2,5),(7,2,3.5),(-6,3,-2),(0,5,0)
])

def test_divide(a,b, expected):
    assert divide(a,b) == expected

# def test_divide_by_zero():
#     with pytest.raises(ValueError, match="Cannot divide by zero"):
#         divide(5,0)

