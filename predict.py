from cog import BasePredictor, Input, Path
from PIL import Image
import os

class Predictor(BasePredictor):
    def predict(
        self,
        image: Path = Input(description="Image to compress"),
        quality: int = Input(
            description="JPEG quality (lower = smaller file, higher = better quality)",
            default=75,
            ge=10,
            le=95
        )
    ) -> Path:
        img = Image.open(image)

        # Convert RGBA/PNG safely to RGB for JPEG
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        output_path = "/tmp/compressed.jpg"

        img.save(
            output_path,
            format="JPEG",
            quality=quality,
            optimize=True
        )

        return Path(output_path)
