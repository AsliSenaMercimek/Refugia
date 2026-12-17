"""Climate refugia identification and conservation priority overlay."""

from __future__ import annotations

import numpy as np


def identify_refugia(
    present_suitable: np.ndarray,
    future_suitable_stack: np.ndarray,
    *,
    min_agreement: float = 0.75,
) -> np.ndarray:
    """Identify pixels suitable in present and in >= min_agreement fraction of future scenarios."""
    if future_suitable_stack.ndim < 2:
        raise ValueError("future_suitable_stack must have scenario axis 0.")
    agreement = np.mean(future_suitable_stack.astype(float), axis=0)
    return present_suitable.astype(bool) & (agreement >= min_agreement)
