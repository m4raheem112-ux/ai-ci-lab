import pytest
from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_new_item():
    assert add_stock({}, "pen", 5) == 5


@pytest.mark.core
def test_add_existing_item():
    assert add_stock({"pen": 2}, "pen", 3) == 5


@pytest.mark.core
def test_remove_stock():
    assert remove_stock({"pen": 5}, "pen", 2) == 3


def test_remove_more_than_available_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 2}, "pen", 3)


def test_low_stock():
    assert low_stock({"pen": 2, "book": 8}, 5) == {"pen": 2}


def test_remove_missing_item_raises():
    with pytest.raises(ValueError):
        remove_stock({}, "pen", 1)
