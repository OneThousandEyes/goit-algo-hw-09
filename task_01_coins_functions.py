from time import perf_counter

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.text import Text


COINS = [50, 25, 10, 5, 2, 1]
console = Console()


def find_coins_greedy(amount, coins=COINS):
    """Повертає розмін монетами за жадібним алгоритмом."""
    if amount < 0:
        raise ValueError("amount має бути >= 0")

    result = {}
    for c in sorted(coins, reverse=True):
        if amount == 0:
            break
        k, amount = divmod(amount, c)
        if k:
            result[c] = k
    return result


def find_coins_dynamic(amount, coins=COINS):
    """Повертає розмін монетами за динамічним програмуванням."""
    if amount < 0:
        raise ValueError("amount має бути >= 0")
    if amount == 0:
        return {}

    coins_sorted = sorted(coins)
    inf = amount + 1

    dp = [0] + [inf] * amount
    prev = [-1] * (amount + 1)

    for s in range(1, amount + 1):
        for c in coins_sorted:
            if c > s:
                break
            if dp[s - c] + 1 < dp[s]:
                dp[s] = dp[s - c] + 1
                prev[s] = c

    if dp[amount] == inf:
        raise ValueError("Неможливо скласти суму з даних монет")

    res = {}
    s = amount
    while s > 0:
        c = prev[s]
        res[c] = res.get(c, 0) + 1
        s -= c

    return dict(sorted(res.items(), reverse=True))


def coins_total(coins_map):
    return sum(k * v for k, v in coins_map.items())


def coins_count(coins_map):
    return sum(coins_map.values())


def make_result_table(title, result):
    """Повертає таблицю з результатами розміну монетами."""
    table = Table(title=title, box=box.SIMPLE_HEAVY)
    table.add_column("Номінал", justify="right")
    table.add_column("К-сть", justify="right")
    table.add_column("Сума", justify="right")

    for c in sorted(result.keys(), reverse=True):
        k = result[c]
        table.add_row(str(c), str(k), str(c * k))

    table.add_section()
    table.add_row(
        Text("Разом", style="bold"),
        Text(str(coins_count(result)), style="bold"),
        Text(str(coins_total(result)), style="bold"),
    )
    return table


def time_it(fn, amount, repeats):
    """Вимірює час виконання fn(amount) за repeats повторів."""
    start = perf_counter()
    for _ in range(repeats):
        fn(amount)
    return perf_counter() - start


def make_bench_table(big_amount):
    """Повертає таблицю з бенчмарком обох алгоритмів."""
    reps_greedy = 100_000
    reps_dynamic = 300

    t_g = time_it(find_coins_greedy, big_amount, reps_greedy)
    t_d = time_it(find_coins_dynamic, big_amount, reps_dynamic)

    table = Table(title="Бенчмарк", box=box.SIMPLE_HEAVY)
    table.add_column("Алгоритм", style="bold")
    table.add_column("Складність", justify="center")
    table.add_column("Сума", justify="right")
    table.add_column("Повторів", justify="right")
    table.add_column("Час, с", justify="right")
    table.add_column("На 1 запуск, мкс", justify="right")

    table.add_row(
        "Greedy",
        "O(1)",
        str(big_amount),
        str(reps_greedy),
        f"{t_g:.4f}",
        f"{(t_g / reps_greedy) * 1_000_000:.2f}",
    )
    table.add_row(
        "Dynamic",
        "O(n)",
        str(big_amount),
        str(reps_dynamic),
        f"{t_d:.4f}",
        f"{(t_d / reps_dynamic) * 1_000_000:.2f}",
    )
    return table


def main():
    amount = 113

    console.print(
        Panel.fit(
            f"[bold]Касова система: розмін монетами[/bold]\n"
            f"Номінали: [cyan]{COINS}[/cyan]\n"
            f"Сума для видачі: [yellow]{amount}[/yellow]",
            box=box.ROUNDED,
        )
    )

    console.print(make_result_table("Greedy результат", find_coins_greedy(amount)))
    console.print(make_result_table("Dynamic результат", find_coins_dynamic(amount)))

    console.print(
        Panel(
            "[bold]Висновок:[/bold]\n"
            "• Для монет [cyan][50, 25, 10, 5, 2, 1][/cyan] обидва методи дають однаковий результат (мінімум монет).\n"
            "• [green]Greedy[/green] працює майже миттєво і не залежить від розміру суми.\n"
            "• [magenta]Dynamic[/magenta] теж дає мінімум, але на великих сумах працює повільніше і потребує більше памʼяті.\n"
            "• Загалом (для інших наборів монет) greedy може бути не оптимальним, а Dynamic — оптимальний завжди.",
            box=box.ROUNDED,
        )
    )

    console.print(make_bench_table(10_000))


if __name__ == "__main__":
    main()
