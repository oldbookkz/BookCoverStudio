from PIL import Image

BOOK_FILL_SQUARE = 0.88
BOOK_FILL_OZON = 0.93


def resize_to_height(image: Image.Image, target_height: int) -> Image.Image:
    """
    Масштабирует изображение с сохранением пропорций.
    """
    width, height = image.size

    scale = target_height / height

    new_width = round(width * scale)
    new_height = round(height * scale)

    return image.resize(
        (new_width, new_height),
        Image.Resampling.LANCZOS
    )


def center_position(canvas_size, image_size, offset_x=0, offset_y=0):
    """
    Вычисляет координаты для центрирования изображения.
    """
    canvas_w, canvas_h = canvas_size
    image_w, image_h = image_size

    x = (canvas_w - image_w) // 2 + offset_x
    y = (canvas_h - image_h) // 2 + offset_y

    return x, y