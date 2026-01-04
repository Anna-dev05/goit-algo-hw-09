from __future__ import annotations
from typing import Dict, List
import timeit

COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Жадібний алгоритм: беремо максимально можливу монету від більшої до меншої.
    Повертає {номінал: кількість} лише для монет, які використали.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")

    result: Dict[int, int] = {}
    remaining = amount

    for coin in sorted(coins, reverse=True):
        if remaining == 0:
            break
        count = remaining // coin
        if count:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Динамічне програмування: мінімізує кількість монет.
    dp[x] = мін. кількість монет для суми x
    prev[x] = монета, яку використали останньою для суми x
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount == 0:
        return {}

    coins_sorted = sorted(coins)
    INF = 10**18

    dp = [INF] * (amount + 1)
    prev = [-1] * (amount + 1)

    dp[0] = 0

    for x in range(1, amount + 1):
        for c in coins_sorted:
            if c > x:
                break
            if dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
                prev[x] = c

    if dp[amount] == INF:
        return {}  

    result: Dict[int, int] = {}
    cur = amount
    while cur > 0:
        c = prev[cur]
        if c == -1:
            break
        result[c] = result.get(c, 0) + 1
        cur -= c

    return dict(sorted(result.items()))


def _format_dict(d: Dict[int, int]) -> str:
    return "{ " + ", ".join(f"{k}: {v}" for k, v in sorted(d.items())) + " }"


def benchmark():
    amounts = [113, 999, 10_000, 50_000]

    print("=== Demo ===")
    for a in [113, 999]:
        g = find_coins_greedy(a)
        dp = find_min_coins(a)
        print(f"Amount: {a}")
        print("  Greedy :", _format_dict(g))
        print("  DP     :", _format_dict(dp))
        print()

    print("=== Benchmark (timeit) ===")
    for a in amounts:
        t_greedy = timeit.timeit(lambda: find_coins_greedy(a), number=2000)
        dp_runs = 200 if a <= 10_000 else 30
        t_dp = timeit.timeit(lambda: find_min_coins(a), number=dp_runs)

        print(f"Amount {a:>6}: greedy={t_greedy:.6f}s (x2000) | dp={t_dp:.6f}s (x{dp_runs})")


if __name__ == "__main__":
    benchmark()
