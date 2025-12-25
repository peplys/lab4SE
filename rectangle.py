# rectangle.py

def area(width, height):
    """Вычисляет площадь прямоугольника."""
    if width < 0 or height < 0:
        raise ValueError("Стороны должны быть неотрицательными")
    return width * height


def perimeter(width, height):
    """Вычисляет периметр прямоугольника."""
    if width < 0 or height < 0:
        raise ValueError("Стороны должны быть неотрицательными")
    return 2 * (width + height)
