from functools import lru_cache


@lru_cache(maxsize=1)
def _reader():
    import easyocr  # loaded on first image, so the app itself starts quickly
    return easyocr.Reader(["en"])


def extract_text_from_image(image):
    return " ".join(_reader().readtext(image, detail=0))
