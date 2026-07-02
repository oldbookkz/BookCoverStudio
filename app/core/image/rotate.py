import cv2


def rotate(image, angle):
    """
    Поворот изображения вокруг центра.

    angle
        >0  по часовой
        <0  против часовой
    """

    if image is None:
        return None

    h, w = image.shape[:2]

    center = (
        w / 2,
        h / 2,
    )

    matrix = cv2.getRotationMatrix2D(
        center,
        angle,
        1.0,
    )

    return cv2.warpAffine(
        image,
        matrix,
        (w, h),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE,
    )