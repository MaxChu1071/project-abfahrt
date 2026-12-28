import pandas as pd
import pytest

from ranking import rank_ski_areas


@pytest.fixture
def areas():
    return pd.DataFrame({
        "ski_area": ["Test A", "Test B", "Test C"],
        "province": ["Vorarlberg", "Carinthia", "Salzburg"],
        "slope_km": [50, 30, 20],
        "overnight_stays": [100_000, 90_000, 20_000],
    })


def test_lowest_tourist_pressure_comes_first(areas):

    result = rank_ski_areas(areas,None)

    assert result["ski_area"].tolist() == ["Test C", "Test A", "Test B"]
    assert result["visitor_per_km"].tolist() == [1000, 2000, 3000]

def test_province_filter_keeps_only_that_province(areas):
    result = rank_ski_areas(areas, "Salzburg")

    assert result["ski_area"].tolist() == ["Test C"]
    assert result["visitor_per_km"].tolist() == [1000]
