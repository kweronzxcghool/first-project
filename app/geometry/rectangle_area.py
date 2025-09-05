def parse_number(value: str) -> float:
    """
    Проверка корректности ввода стороны прямоугольника
    :param value: пользовательский ввод длины стороны
    :return: число (float)
    """
    if not value or not value.strip():
        raise ValueError("Значение стороны не может быть пустым")

    input_data = value.strip().replace(',', '.')

    try:
        number = float(input_data)
    except ValueError:
        raise ValueError("Введено не числовое значение стороны")

    if number <= 0:
        raise ValueError("Сторона должна быть положительным числом")

    return number

def rectangle_area(width: str, height: str) -> float:
    """
    Нахождение площади прямоугольника
    :param width: ширина прямоугольника
    :param height: высота прямоугольника
    :return: площадь прямоугольника
    """
    w = parse_number(width)
    h = parse_number(height)
    return w * h