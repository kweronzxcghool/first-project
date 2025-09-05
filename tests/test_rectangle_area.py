import pytest
from app.geometry.rectangle_area import rectangle_area


def test_rectangle_area_correct_length():
    """
    Проверка целых положительных значений длин сторон прямоугольника
    :return:
    """
    # Arrange
    width = "3"
    height = "5"
    expected_result = 15

    # Act
    actual_result = rectangle_area(width, height)

    # Assert
    assert actual_result == pytest.approx(expected_result)

def test_rectangle_area_string_data():
    """
    Тестирование вычисления площади со строкой в качестве стороны прямоугольника
    """
    # Arrange
    width = "hello"
    height = "5.2"

    # Act
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    # Assert
    assert str(exc_info.value) == "Введено не числовое значение стороны"

def test_rectangle_area_float_with_dot():
    """
    Проверка вычисления площади с дробными числами через точку
    """
    # Arrange
    width = "2.5"
    height = "4.0"
    expected_result = 10.0

    # Act
    actual_result = rectangle_area(width, height)

    # Assert
    assert actual_result == pytest.approx(expected_result)

def test_rectangle_area_float_with_comma():
    """
    Проверка вычисления площади с дробными числами через запятую
    """
    # Arrange
    width = "2,5"
    height = "4.0"
    expected_result = 10.0

    # Act
    actual_result = rectangle_area(width, height)

    # Assert
    assert actual_result == pytest.approx(expected_result)

def test_rectangle_area_single_zero():
    """
    Проверка, что ноль как сторона вызывает ошибку
    """
    # Arrange
    width = "0"
    height = "5"

    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    assert str(exc_info.value) == "Сторона должна быть положительным числом"

def test_rectangle_area_negative_number():
    """
    Проверка, что отрицательное число вызывает ошибку
    """
    # Arrange
    width = "-3"
    height = "4"

    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    assert str(exc_info.value) == "Сторона должна быть положительным числом"

def test_rectangle_area_empty_string():
    """
    Проверка, что пустая строка вызывает ошибку
    """
    # Arrange
    width = ""
    height = "5"

    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    assert str(exc_info.value) == "Значение стороны не может быть пустым"

def test_rectangle_area_whitespace_only():
    """
    Проверка, что строка с пробелами воспринимается как пустая/некорректная
    """
    # Arrange
    width = "   "
    height = "5"

    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    assert str(exc_info.value) == "Введено не числовое значение стороны"

def test_rectangle_area_large_numbers():
    """
    Проверка корректности вычисления с большими числами
    """
    # Arrange
    width = "1000.5"
    height = "200.2"
    expected_result = 1000.5 * 200.2  # 200300.1

    # Act
    actual_result = rectangle_area(width, height)

    # Assert
    assert actual_result == pytest.approx(expected_result)