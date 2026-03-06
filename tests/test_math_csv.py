import pandas as pd
from app_api.maths.mon_module import add, sub, square, print_data

def test_math_functions():
    assert add(1, 2) == 3
    assert sub(5, 3) == 2
    assert square(4) == 16

def test_print_data():
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    n = print_data(df)
    assert n == 2