from PIL import Image, ImageOps

def prepare_grayscale(image: Image.Image, size: tuple[int, int] = (224, 224)) -> Image.Image:
    """Deterministic grayscale resize/pad; dataset normalization is separate."""
    if size[0] <= 0 or size[1] <= 0:
        raise ValueError("size dimensions must be positive")
    image = ImageOps.grayscale(image)
    return ImageOps.pad(image, size, method=Image.Resampling.BILINEAR, color=0)
