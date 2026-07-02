from PIL import Image


SQUARE_SIZE = (2000, 2000)
OZON_SIZE = (1500, 2000)


def create_square_canvas():
    """
    Создает квадратный белый холст 2000×2000.
    """
    return Image.new(
        "RGBA",
        SQUARE_SIZE,
        (255, 255, 255, 255)
    )


def create_ozon_canvas():
    """
    Создает белый холст 1500×2000.
    """
    return Image.new(
        "RGBA",
        OZON_SIZE,
        (255, 255, 255, 255)
    )