def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            selected_items.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    item_names = list(items.keys())
    n = len(item_names)

    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = item_names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for current_budget in range(budget + 1):
            if cost <= current_budget:
                dp[i][current_budget] = max(
                    dp[i - 1][current_budget],
                    dp[i - 1][current_budget - cost] + calories,
                )
            else:
                dp[i][current_budget] = dp[i - 1][current_budget]

    selected_items = []
    remaining_budget = budget

    for i in range(n, 0, -1):
        if dp[i][remaining_budget] != dp[i - 1][remaining_budget]:
            name = item_names[i - 1]
            selected_items.append(name)
            remaining_budget -= items[name]["cost"]

    selected_items.reverse()

    total_cost = sum(items[item]["cost"] for item in selected_items)
    total_calories = sum(items[item]["calories"] for item in selected_items)

    return selected_items, total_cost, total_calories


def print_result(title, result):
    selected_items, total_cost, total_calories = result

    print(title)
    print(f"Обрані страви: {', '.join(selected_items)}")
    print(f"Загальна вартість: {total_cost}")
    print(f"Загальна калорійність: {total_calories}")
    print()


def main():
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }

    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print_result("Жадібний алгоритм:", greedy_result)
    print_result("Динамічне програмування:", dp_result)


if __name__ == "__main__":
    main()