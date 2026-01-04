def find_coins_greedy(amount):
    denominations = [50, 25, 10, 5, 2, 1]

    result = {}

    for coin in denominations:
        if amount >= coin:
            left = amount % coin
            count = (amount - left) / coin
            amount = left
            result[coin] = int(count)

    return result


def find_min_coins(amount):
    denominations = [50, 25, 10, 5, 2, 1]
    min_coins_count = [float("inf")] * (amount + 1)
    min_coins_count[0] = 0

    last_coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in denominations:
            if i >= coin and min_coins_count[i - coin] + 1 < min_coins_count[i]:
                min_coins_count[i] = min_coins_count[i - coin] + 1
                last_coin_used[i] = coin

    if min_coins_count[amount] == float("inf"):
        return {}

    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result


def main():
    print(find_coins_greedy(113))
    print(find_min_coins(113))


if __name__ == "__main__":
    main()
