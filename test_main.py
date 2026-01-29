import pytest

from main import calc



""" ##ПАРАМЕТРИЗАЦИЯ
@pytest.mark.parametrize("a,b,expected",[
    (2,3,5),
    (0,0,0),
    (-1,1,0),
    (19921293,21412414,41333707),
])
def test_add(a,b,expected):

    assert calc(a,b) == expected
"""

""" ##ФИКСТУРЫ
@pytest.fixture 
def numbers():
    return 2,3


def test_add(numbers):
    a,b = numbers
    assert calc(a,b) == 5

"""