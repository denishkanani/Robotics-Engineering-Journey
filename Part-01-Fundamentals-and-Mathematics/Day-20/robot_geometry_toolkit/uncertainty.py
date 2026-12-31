"""Simple Gaussian uncertainty and sensor fusion utilities."""

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class GaussianEstimate:
    """A scalar Gaussian estimate represented by mean and variance."""

    mean: float
    variance: float

    def __post_init__(self):
        if not np.isfinite(self.mean) or not np.isfinite(self.variance):
            raise ValueError("Mean and variance must be finite.")
        if self.variance < 0:
            raise ValueError("Variance cannot be negative.")

    @property
    def standard_deviation(self) -> float:
        return float(np.sqrt(self.variance))

    def confidence_interval(self, sigma_count: float = 1.0):
        """Return the approximate mean +/- sigma_count standard deviations."""
        if sigma_count < 0:
            raise ValueError("sigma_count must be non-negative.")
        spread = sigma_count * self.standard_deviation
        return (self.mean - spread, self.mean + spread)


def sample_statistics(values):
    """Return sample mean, sample variance and sample standard deviation."""
    data = np.asarray(values, dtype=float)

    if data.ndim != 1 or data.size < 2:
        raise ValueError("Provide at least two one-dimensional samples.")
    if not np.all(np.isfinite(data)):
        raise ValueError("Samples must be finite.")

    mean = float(np.mean(data))
    variance = float(np.var(data, ddof=1))
    standard_deviation = float(np.std(data, ddof=1))
    return mean, variance, standard_deviation


def fuse_independent(estimates):
    """Fuse independent unbiased Gaussian estimates by inverse variance."""
    items = list(estimates)
    if not items:
        raise ValueError("Provide at least one estimate.")

    if any(item.variance <= 0 for item in items):
        raise ValueError("Fusion requires strictly positive variances.")

    weights = np.array([1.0 / item.variance for item in items])
    means = np.array([item.mean for item in items])

    fused_mean = float(np.sum(weights * means) / np.sum(weights))
    fused_variance = float(1.0 / np.sum(weights))

    return GaussianEstimate(fused_mean, fused_variance)


def add_gaussian_noise(values, noise_std: float, seed=None) -> np.ndarray:
    """Add reproducible Gaussian noise to an array of values."""
    data = np.asarray(values, dtype=float)

    if noise_std < 0 or not np.isfinite(noise_std):
        raise ValueError("Noise standard deviation must be non-negative.")
    if not np.all(np.isfinite(data)):
        raise ValueError("Input values must be finite.")

    rng = np.random.default_rng(seed)
    return data + rng.normal(0.0, noise_std, size=data.shape)
