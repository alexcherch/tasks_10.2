import pytest
from src.main import calculate_taxes

@pytest.fixture
def standard_tax_rate():
    """Фикстура для стандартной налоговой ставки."""
    return 20.0

def test_calculate_taxes_success(standard_tax_rate):
    """Тест базового успешного сценария."""
    prices = [100.0, 200.0]
    expected = [120.0, 240.0]
    assert calculate_taxes(prices, standard_tax_rate) == expected

@pytest.mark.parametrize("prices, tax_rate, expected", [
    ([1000], 0, [1000]),          # Нулевой налог
    ([500.5], 10, [550.55]),      # Дробные значения
    ([], 20, []),                 # Пустой список цен
])
def test_calculate_taxes_parametrized(prices, tax_rate, expected):
    """Параметризованный тест для разных граничных случаев."""
    assert calculate_taxes(prices, tax_rate) == expected

def test_negative_tax_rate():
    """Проверка исключения при отрицательном налоге."""
    with pytest.raises(ValueError, match='Неверный налоговый процент'):
        calculate_taxes([100], -1)

@pytest.mark.parametrize("invalid_prices", [
    ([100, -50, 200]),  # Отрицательная цена
    ([0, 100]),         # Цена равна нулю
])
def test_invalid_prices(invalid_prices, standard_tax_rate):
    """Проверка исключения при некорректной цене (<= 0)."""
    with pytest.raises(ValueError, match='Неверная цена'):
        calculate_taxes(invalid_prices, standard_tax_rate)
