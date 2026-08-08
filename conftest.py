import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    """Фикстура, которая создает экземпляр BooksCollector для каждого теста"""
    return BooksCollector()