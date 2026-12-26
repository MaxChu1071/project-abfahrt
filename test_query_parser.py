import pytest
from query_parser import extract_filters

@pytest.mark.parametrize("question, expected", [
    ("Ich will 3 Skigebiete in der Nähe von Filzmoos finden", {"province": "Salzburg", "max_results": 3}),
    ("I want to go skiing in Carinthia", {"province": "Carinthia"}),
    ("What's the weather in Vienna?", None),
    ("3 ski areas in Bavaria", None),
])
def test_extract_filters(question, expected):
    assert extract_filters(question) == expected