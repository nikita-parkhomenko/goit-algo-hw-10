import timeit

COINS = [50, 25, 10, 5, 2, 1]


# Жадібний алгоритм


def find_coins_greedy(amount):
    """Повертає словник {номінал: кількість} жадібним методом."""
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


# Динамічне програмування


def find_min_coins(amount):
    """Повертає словник {номінал: кількість} методом ДП (мінімум монет)."""
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    while amount > 0:
        coin = coin_used[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin

    return dict(sorted(result.items()))


def demo(amount):
    print(f"\nСума: {amount}")
    print(f"  Жадібний:  {find_coins_greedy(amount)}")
    print(f"  ДП:        {find_min_coins(amount)}")


demo(113)
demo(11)

print("\n--- Порівняння часу (timeit, 1000 повторів) ---")

for amount in [113, 1_000, 10_000]:
    t_greedy = timeit.timeit(lambda: find_coins_greedy(amount), number=1000)
    t_dp = timeit.timeit(lambda: find_min_coins(amount), number=1000)
    print(f"\nСума {amount}:")
    print(f"  Жадібний: {t_greedy:.4f} сек")
    print(f"  ДП:       {t_dp:.4f} сек")
