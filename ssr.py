"""Semantic Similarity Rating helpers."""

import numpy as np


def compute_ssr_pmf(
    response_embs: np.ndarray,
    ref_embs: np.ndarray,
    epsilon: float = 0.0,
) -> np.ndarray:
    """Convert response embeddings to valid PMFs over reference statements."""
    response_norms = np.linalg.norm(response_embs, axis=1, keepdims=True)
    reference_norms = np.linalg.norm(ref_embs, axis=1, keepdims=True)
    resp_norm = np.divide(
        response_embs,
        response_norms,
        out=np.zeros_like(response_embs, dtype=float),
        where=response_norms != 0,
    )
    ref_norm = np.divide(
        ref_embs,
        reference_norms,
        out=np.zeros_like(ref_embs, dtype=float),
        where=reference_norms != 0,
    )

    cos = (1 + resp_norm @ ref_norm.T) / 2
    numerator = cos - cos.min(axis=1, keepdims=True)

    if epsilon > 0:
        min_indices = np.argmin(cos, axis=1)
        for row_index, column_index in enumerate(min_indices):
            numerator[row_index, column_index] += epsilon

    denominator = numerator.sum(axis=1, keepdims=True)
    probabilities = np.divide(
        numerator,
        denominator,
        out=np.zeros_like(numerator),
        where=denominator != 0,
    )
    degenerate_rows = np.isclose(denominator[:, 0], 0)
    probabilities[degenerate_rows] = 1 / ref_embs.shape[0]
    return probabilities
