"""
validation_agent.py — filters obviously-bad uploads before they waste
a YOLO/OpenCV call and an OpenAI request.

The original version of this function was a stub that always returned
True ("Replace with NSFW or meme classifier later"). A full NSFW/meme
classifier is a real model-training project on its own — out of scope
here — but "always True" isn't validation at all, it's a placeholder
pretending to be a feature. These are real, cheap, deterministic
checks instead:

  - file actually opens as an image
  - not absurdly small (screenshots of memes/text are usually tiny or
    have extreme aspect ratios)
  - not blank/near-solid-color (blurry thumb-over-lens photos, or a
    photo of a wall, aren't useful civic reports)
  - not extremely blurry (motion blur below a sharpness threshold)

None of this is a neural network — it's real code catching real junk
uploads, honestly labeled as heuristic quality checks.
"""

import cv2
import numpy as np

MIN_DIMENSION = 120
BLUR_VARIANCE_THRESHOLD = 15.0   # Laplacian variance below this = likely too blurry to be useful
FLAT_STDDEV_THRESHOLD = 6.0      # near-solid-color images (blank walls, black frames)


def validate_image(file_path) -> bool:
    img = cv2.imread(file_path)
    if img is None:
        return False  # not a readable image at all

    h, w = img.shape[:2]
    if h < MIN_DIMENSION or w < MIN_DIMENSION:
        return False

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Blur check — Laplacian variance is a standard, real "is this photo sharp" signal
    blur_variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    if blur_variance < BLUR_VARIANCE_THRESHOLD:
        return False

    # Flatness check — near-solid-color frame (e.g. pointed at the sky, a wall, a black frame)
    if float(np.std(gray)) < FLAT_STDDEV_THRESHOLD:
        return False

    return True
