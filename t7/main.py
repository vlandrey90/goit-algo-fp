import random
from collections import Counter

import matplotlib.pyplot as plt


def roll_dice_simulation(number_of_rolls):
    results = Counter()

    for _ in range(number_of_rolls):
        dice_1 = random.randint(1, 6)
        dice_2 = random.randint(1, 6)
        dice_sum = dice_1 + dice_2
        results[dice_sum] += 1

    return results


def calculate_probabilities(results, number_of_rolls):
    probabilities = {}

    for dice_sum in range(2, 13):
        probabilities[dice_sum] = results[dice_sum] / number_of_rolls * 100

    return probabilities


def get_analytical_probabilities():
    return {
        2: 1 / 36 * 100,
        3: 2 / 36 * 100,
        4: 3 / 36 * 100,
        5: 4 / 36 * 100,
        6: 5 / 36 * 100,
        7: 6 / 36 * 100,
        8: 5 / 36 * 100,
        9: 4 / 36 * 100,
        10: 3 / 36 * 100,
        11: 2 / 36 * 100,
        12: 1 / 36 * 100,
    }


def print_comparison_table(monte_carlo_probabilities, analytical_probabilities):
    print("Сума | Монте-Карло | Аналітична | Різниця")
    print("-" * 47)

    for dice_sum in range(2, 13):
        monte_carlo = monte_carlo_probabilities[dice_sum]
        analytical = analytical_probabilities[dice_sum]
        difference = abs(monte_carlo - analytical)

        print(
            f"{dice_sum:>4} | "
            f"{monte_carlo:>10.2f}% | "
            f"{analytical:>9.2f}% | "
            f"{difference:>6.2f}%"
        )


def draw_chart(monte_carlo_probabilities, analytical_probabilities):
    sums = list(range(2, 13))

    monte_carlo_values = [monte_carlo_probabilities[dice_sum] for dice_sum in sums]
    analytical_values = [analytical_probabilities[dice_sum] for dice_sum in sums]

    x = range(len(sums))
    width = 0.4

    plt.figure(figsize=(10, 6), num="Метод Монте-Карло: кидання двох кубиків")

    plt.bar(
        [i - width / 2 for i in x],
        monte_carlo_values,
        width=width,
        label="Монте-Карло",
    )

    plt.bar(
        [i + width / 2 for i in x],
        analytical_values,
        width=width,
        label="Аналітичні значення",
    )

    plt.xlabel("Сума чисел на двох кубиках")
    plt.ylabel("Ймовірність, %")
    plt.title("Порівняння ймовірностей методом Монте-Карло")
    plt.xticks(x, sums)
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    plt.show()


def main():
    number_of_rolls = 100_000

    results = roll_dice_simulation(number_of_rolls)
    monte_carlo_probabilities = calculate_probabilities(results, number_of_rolls)
    analytical_probabilities = get_analytical_probabilities()

    print(f"Кількість кидків: {number_of_rolls}")
    print_comparison_table(monte_carlo_probabilities, analytical_probabilities)

    draw_chart(monte_carlo_probabilities, analytical_probabilities)


if __name__ == "__main__":
    main()