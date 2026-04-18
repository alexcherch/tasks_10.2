def calculate_tax(price: float, tax_rate: float, *, discount: float = 0, precision: int = 2) -> float:
    """
    Вычисляет стоимость товара с учетом налога и скидки.
    """
    args = [price, tax_rate, discount, precision]
    if not all(isinstance(arg, (int, float)) for arg in args):
        raise TypeError("Аргументы должны быть int или float")

    if price <= 0:
        raise ValueError("Неверная цена")
    if not (0 <= tax_rate < 100):
        raise ValueError("Неверный налоговый процент")
    if not (0 <= discount < 100):
        raise ValueError("Неверный процент скидки")

    price_with_tax = price + (price * tax_rate / 100)

    final_price = price_with_tax - (price_with_tax * discount / 100)

    return round(float(final_price), precision)
