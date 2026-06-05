import timeit

# Жадібний алгоритм
def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    change = {}
    for coin in coins:
        coin_quantity = amount // coin
        amount -= coin_quantity * coin
        if coin_quantity:
            change[coin] = coin_quantity
    return change

# Алгоритм динамічного програмування
def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    min_coins = [0] + [float('inf')] * (amount) # мінімальнa кількість монет для кожної суми
    used_coins = [0] * (amount + 1)             # монета яка була використана останньою
    result = {}
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and min_coins[i - coin] + 1 < min_coins[i]:
                # оновлюємо, якщо знайшли краще значення
                min_coins[i] = min_coins[i - coin] + 1
                used_coins[i] = coin
    
    while amount != 0:
        coin = used_coins[amount]
        if coin in result: 
            result[coin] += 1
        else: 
            result[coin] = 1
        amount -= coin
    return result

if __name__ == '__main__':
    time_greedy_small = timeit.timeit(lambda: find_coins_greedy(73), number=1000)
    time_dp_small = timeit.timeit(lambda: find_min_coins(73), number=1000)
    time_greedy_large = timeit.timeit(lambda: find_coins_greedy(737), number=1000)
    time_dp_large = timeit.timeit(lambda: find_min_coins(737), number=1000)
    diff_small = time_dp_small / time_greedy_small
    dif_large = time_dp_large / time_greedy_large
    
    # with open('readme.md', 'a', encoding='utf-8') as f:
    #     f.write('РЕЗУЛЬТАТИ'.center(50, '-') + '\n')
    #     f.write('Час виконання для малих сум:\n')
    #     f.write(f"Жадібного алгоритму: {time_greedy_small}\n")
    #     f.write(f"Динамічного програмування: {time_dp_small}\n")
    #     f.write(f"Жадібний алгоритм у {int(diff_small)} разів швидший\n")
    #     f.write('\nДля великих сум:\n')
    #     f.write(f"Жадібного алгоритму: {time_greedy_large}\n")
    #     f.write(f"Динамічного програмування: {time_dp_large}\n")
    #     f.write(f"Жадібний алгоритм у {int(dif_large)} разів швидший\n")

print(find_coins_greedy(73))
print(find_min_coins(73))
print(find_coins_greedy(737))
print(find_min_coins(737))
