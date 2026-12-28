"""Train a linear model on data.csv and save it for predict.py."""

import csv
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("data.csv")
MODEL_FILE = Path(__file__).with_name("params.json")

LEARNING_RATE = 0.5
EPOCHS = 1000


def read_data():
    mileages = []
    prices = []

    with DATA_FILE.open() as file:
        for row in csv.DictReader(file):
            mileages.append(float(row["km"]))
            prices.append(float(row["price"]))

    if not mileages:
        raise ValueError("data.csv contains no cars")

    return mileages, prices


def mean(values):
    return sum(values) / len(values)


def estimate_price(mileage, theta0, theta1):
    return theta0 + theta1 * mileage


def train(mileages, prices):
    """Learn theta0 and theta1 with the subject's gradient descent formulas."""
    mileage_scale = max(mileages)
    if mileage_scale == 0:
        raise ValueError("Mileage values are too small to scale")

    # Raw km values make the theta1 gradient enormous. Training therefore uses
    # mileage / max_mileage, while the learned parameters are converted back
    # to raw km before they are saved.
    scaled_mileages = [mileage / mileage_scale for mileage in mileages]

    theta0 = 0.0
    theta1 = 0.0

    for _ in range(EPOCHS):
        errors = [
            estimate_price(mileage, theta0, theta1) - price
            for mileage, price in zip(scaled_mileages, prices)
        ]

        tmp_theta0 = LEARNING_RATE * mean(errors)
        tmp_theta1 = LEARNING_RATE * mean([
            error * mileage
            for error, mileage in zip(errors, scaled_mileages)
        ])

        # Update both parameters at the same time, as the subject requires.
        theta0 = theta0 - tmp_theta0
        theta1 = theta1 - tmp_theta1

    # Convert the slope from "price per scaled mileage" to "price per km".
    theta1 = theta1 / mileage_scale

    return theta0, theta1


def main():
    mileages, prices = read_data()
    theta0, theta1 = train(mileages, prices)

    final_loss = mean([
        (estimate_price(mileage, theta0, theta1) - price) ** 2
        for mileage, price in zip(mileages, prices)
    ])

    MODEL_FILE.write_text(
        json.dumps({"theta0": theta0, "theta1": theta1}, indent=2) + "\n"
    )

    print(f"Trained on {len(mileages)} cars in {EPOCHS} epochs")
    print(f"Final loss: {final_loss:,.2f}")
    print(f"Saved theta0 = {theta0:.6f}")
    print(f"Saved theta1 = {theta1:.9f}")


if __name__ == "__main__":
    main()
