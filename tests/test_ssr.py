import unittest

import numpy as np

from ssr import compute_ssr_pmf


class ComputeSsrPmfTests(unittest.TestCase):
    def test_returns_uniform_distribution_when_all_similarities_match(self):
        responses = np.array([[1.0, 0.0]])
        references = np.array([[1.0, 0.0], [1.0, 0.0], [1.0, 0.0]])

        result = compute_ssr_pmf(responses, references)

        np.testing.assert_allclose(result, [[1 / 3, 1 / 3, 1 / 3]])
        np.testing.assert_allclose(result.sum(axis=1), [1.0])

    def test_normalizes_non_degenerate_similarity_scores(self):
        responses = np.array([[1.0, 0.0]])
        references = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0]])

        result = compute_ssr_pmf(responses, references)

        np.testing.assert_allclose(result.sum(axis=1), [1.0])
        self.assertGreater(result[0, 0], result[0, 1])
        self.assertGreater(result[0, 1], result[0, 2])

    def test_handles_zero_embeddings_without_nan_values(self):
        responses = np.array([[0.0, 0.0]])
        references = np.array([[1.0, 0.0], [0.0, 1.0]])

        result = compute_ssr_pmf(responses, references)

        np.testing.assert_allclose(result, [[0.5, 0.5]])
        self.assertFalse(np.isnan(result).any())


if __name__ == "__main__":
    unittest.main()
