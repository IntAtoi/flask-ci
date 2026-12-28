import copy

import pytest

from app import create_app
from app.routes import items

ORIGINAL_ITEMS = copy.deepcopy(items)


@pytest.fixture
def client():
    # перед кожним тестом повертаємо початкові дані
    items.clear()
    items.update(copy.deepcopy(ORIGINAL_ITEMS))
    return create_app({"TESTING": True}).test_client()
