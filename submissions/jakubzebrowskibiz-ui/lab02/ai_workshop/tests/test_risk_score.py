import pytest
from risk_score import calculate_risk_score


def test_calculate_risk_score_returns_float():
    result = calculate_risk_score(50, 200, 150)
    assert isinstance(result, float)


def test_calculate_risk_score_expected_value():
    # ręcznie: 52*0.2 + 240*0.05 - 150*0.03 = 10.4 + 12.0 - 4.5 = 17.9
    # (w oryginale było 18.9 – błędny był test, nie funkcja)
    assert calculate_risk_score(52, 240, 150) == 17.9


def test_calculate_risk_score_invalid_age():
    with pytest.raises(ValueError):
        calculate_risk_score(-1, 240, 150)


def test_calculate_risk_score_zero_heart_rate_is_invalid():
    # własny przypadek brzegowy: max_heart_rate = 0 jest niedozwolone
    with pytest.raises(ValueError):
        calculate_risk_score(50, 200, 0)


def test_calculate_risk_score_can_be_negative():
    # cholesterol 0 i wysokie tętno -> 10*0.2 + 0 - 200*0.03 = -4.0, bez błędu
    assert calculate_risk_score(10, 0, 200) == -4.0
