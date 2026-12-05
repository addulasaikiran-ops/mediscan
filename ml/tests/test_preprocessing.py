from PIL import Image
import pytest
from medvision_ml.preprocessing import prepare_grayscale

def test_prepare_grayscale_returns_expected_size_and_mode():
    image = Image.new("RGB", (320, 180), color=(100, 120, 140))
    result = prepare_grayscale(image, (224, 224))
    assert result.size == (224, 224)
    assert result.mode == "L"

def test_prepare_grayscale_rejects_invalid_size():
    with pytest.raises(ValueError):
        prepare_grayscale(Image.new("L", (20, 20)), (0, 224))
