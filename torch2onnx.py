from __future__ import annotations

import argparse
from enum import Enum
from typing import TYPE_CHECKING

from rfdetr.detr import RFDETRBase, RFDETRLarge, RFDETRMedium, RFDETRNano, RFDETRSmall

if TYPE_CHECKING:
    from rfdetr.detr import RFDETR


class ModelSize(str, Enum):
    BASE = "base"
    NANO = "nano"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"

    def build_model(self) -> RFDETR:
        if self == ModelSize.BASE:
            return RFDETRBase()
        elif self == ModelSize.NANO:
            return RFDETRNano()
        elif self == ModelSize.SMALL:
            return RFDETRSmall()
        elif self == ModelSize.MEDIUM:
            return RFDETRMedium()
        elif self == ModelSize.LARGE:
            return RFDETRLarge()
        else:
            raise ValueError(f"Unknown model size: {self}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "model_size",
        type=ModelSize,
        choices=["base", "nano", "small", "medium", "large"],
    )

    args = parser.parse_args()

    model_size: ModelSize = args.model_size
    model = model_size.build_model()

    model.export()


if __name__ == "__main__":
    main()
