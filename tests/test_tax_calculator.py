import pytest

from src.tax_calculator import calculate_tax

@pytest.mark.parametrize("price, tax_rate, expected", [
    (100.0, 10.0, 110.0),
    (50.0, 5.0, 52.5),
    (1.0, 0.0, 1.0),
])
def test_calculate_tax_success(price, tax_rate, expected):
    """Проверка правильности расчетов."""
    assert calculate_tax(price, tax_rate) == expected

@pytest.mark.parametrize("price", [0, -1, -100.5])
def test_calculate_tax_invalid_price(price):
    """Проверка ошибки при не положительной цене (<= 0)."""
    with pytest.raises(ValueError, match="Неверная цена"):
        calculate_tax(price, 10)

@pytest.mark.parametrize("tax_rate", [-0.1, 100, 150])
def test_calculate_tax_invalid_rate(tax_rate):
    """Проверка ошибки при некорректном проценте налога."""
    with pytest.raises(ValueError, match="Неверный налоговый процент"):
        calculate_tax(100, tax_rate)

def test_discount_calculation():
    """Скидка берется от цены с учетом налога: (100 + 10%) - 10% = 110 - 11 = 99.0"""
    assert calculate_tax(100, 10, discount=10) == 99.0

def test_rounding():
    """Проверка округления по умолчанию (2 знака) и кастомного."""
    # (100 + 10%) - 5% = 104.5. Без округления при других числах могут быть хвосты.
    assert calculate_tax(100, 5.55, discount=1.11) == 104.38  # 105.55 - 1.171605
    assert calculate_tax(100, 5.55, discount=1.11, precision=1) == 104.4

def test_invalid_types():
    """Проверка на некорректные типы данных."""
    with pytest.raises(TypeError, match="Аргументы должны быть int или float"):
        calculate_tax("100", 10)
    with pytest.raises(TypeError, match="Аргументы должны быть int или float"):
        calculate_tax(100, 10, discount="5")

def test_positional_arguments_constraint():
    """Проверка, что более двух позиционных аргументов вызывают ошибку."""
    with pytest.raises(TypeError):
        # Попытка передать скидку позиционно (3-м аргументом)
        calculate_tax(100, 10, 5)
