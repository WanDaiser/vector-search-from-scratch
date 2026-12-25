import pytest
from arama import benzerlik
def test_benzerlik(): 
    a = [3,1]
    b = [6,2]
    assert benzerlik(a, b) == pytest.approx(1.0)
    a = [1, 0]
    b = [0, 1]
    assert benzerlik(a, b) == pytest.approx(0.0)
    a = [3,1]
    b = [-3,-1]
    assert benzerlik(a, b) == pytest.approx(-1.0)
    a = [0,0]
    b = [1,3]
    assert benzerlik(a, b) == pytest.approx(0.0)
