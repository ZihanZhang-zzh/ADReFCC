"""Illustrate fine-grained counting metrics using the counts printed in the paper."""

from statistics import mean


def main():
    # Category, ground-truth count, displayed ADReFCC count (one image).
    counts = [
        ("Standing", 3, 4),
        ("Sitting", 1, 1),
        ("Walking", 44, 41),
        ("Riding", 3, 5),
    ]
    print(f"{'Category':<11} {'Ground truth':>13} {'Prediction':>11} {'Absolute error':>15}")
    for category, target, prediction in counts:
        print(f"{category:<11} {target:>13} {prediction:>11} {abs(prediction - target):>15}")

    target_total = sum(target for _, target, _ in counts)
    prediction_total = sum(prediction for _, _, prediction in counts)
    cmae = mean(abs(prediction - target) for _, target, prediction in counts)
    omae = abs(prediction_total - target_total)
    print(f"{'Total':<11} {target_total:>13} {prediction_total:>11}")
    print(f"CMAE: {cmae:.2f}")
    print(f"OMAE: {omae:.2f}")


if __name__ == "__main__":
    main()
