def add(a: float, b: float) -> float:
    """возвращает сумму двух чисел."""
    return a+b

def subtract(a: float, b: float) -> float:
    """возвращает разность двух чисел."""
    return a-b

def multiply(a: float, b: float) -> float:
    """возвращает произведение двух чисел."""
    return a*b

def divide(a: float, b: float) -> float:
    """возвращает частное двух чисел. вызывает ошибку при делении на ноль."""
    if b == 0:
	raise ValueError(""деление на ноль"")
    return a/b
