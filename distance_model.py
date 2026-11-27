"""Reconstructed July 24, 2026 pixel-size calibration script."""

from pathlib import Path

import joblib
import numpy as np
from scipy.optimize import curve_fit

MODEL_DIR = Path(__file__).resolve().parent

pixels = np.array([
    440, 416, 390,
    330, 340, 310,
    220, 220, 218,
    174, 170, 173,
    135, 137, 137,
    118, 116, 121,
    101, 97, 100,
    91, 90, 88,
    74, 79, 79,
    74, 69, 71,
    64, 61, 61,
    60, 60, 59,
    61, 53, 54,
    51, 52, 50,
    34, 46, 34,
    44, 45, 44,
    29, 28, 40,
    28, 26, 25,
    25, 26, 25,
    26, 26, 25,
    25, 23, 23,
    23, 24, 23,
])
distances = np.repeat(np.arange(5, 111, 5), 3)


def exponential_model(distance, a, b, c):
    return a * np.exp(-b * distance) + c


def linear_model(distance, m, b):
    return m * distance + b


def train_models():
    exp_params, _ = curve_fit(
        exponential_model, distances, pixels,
        p0=[500, 0.03, 20], maxfev=10000,
    )
    linear_params, _ = curve_fit(
        linear_model, distances[41:], pixels[41:],
        p0=[-1, 500], maxfev=10000,
    )
    joblib.dump(exp_params, MODEL_DIR / 'exponential_pixel_distance_model.pkl')
    joblib.dump(linear_params, MODEL_DIR / 'linear_pixel_distance_model.pkl')
    return exp_params, linear_params


def main():
    exp_params, linear_params = train_models()
    from tracking import pixels_to_distance

    predicted = np.array([pixels_to_distance(pixel) for pixel in pixels])
    errors = predicted - distances
    print('Exponential parameters:', exp_params)
    print('Linear parameters:', linear_params)
    print(f'MAE: {np.mean(np.abs(errors)):.3f} cm')
    print(f'RMSE: {np.sqrt(np.mean(errors**2)):.3f} cm')
    print(f'Maximum absolute error: {np.max(np.abs(errors)):.3f} cm')


if __name__ == '__main__':
    main()
