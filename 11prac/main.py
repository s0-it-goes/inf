import algorithms as alg

if __name__ == "__main__":
    assert alg.reverse_number(1234) == 4321
    assert alg.reverse_number(1200) == 21
    assert alg.gcd(48, 18) == 6
    assert alg.is_prime(17) is True
    assert alg.fibonacci(6) == 8
    assert alg.max_increasing_len([1, 3, 5, 2, 4]) == 3
    assert abs(alg.sqrt_newton(25, 1e-6) - 5.0) <= 1e-6
    assert alg.second_max([10, 20, 4, 45, 99]) == 45
    assert alg.count_primes_up_to(10) == 4
    print("Все базовые проверки пройдены успешно!")


    #print(alg.is_prime(10))
    assert alg.reverse_number(10**10) == 1 # очень большое число
    assert alg.reverse_number(0) == 0 # проверка на ноль
    assert alg.reverse_number(-1000) == 0 # проверка с отрицательным числом

    assert alg.gcd(12374124147, 3) == 3 # проверка очень большое число a
    assert alg.gcd(10, 10**15) == 10 # проверка очень большое число b
    assert alg.gcd(-1000, 10) == 10 # проверка с отрицательным числом
    assert alg.gcd(0, 0) == 0 # проверка на ноль

    assert alg.is_prime(1000000007) is True # большое число
    assert alg.is_prime(0) is False # проверка на число n < 1
    assert alg.is_prime(10) is False # не простое число

    assert alg.fibonacci(100) == 354224848179261915075 # большое число
    assert alg.fibonacci(0) == 0 # проверка на 0
    assert alg.fibonacci(-10) == 1 # отрицательное число

    assert alg.max_increasing_len([1, 3, 5, 2, 4] * 10**3) == 3 # длинный список
    assert alg.max_increasing_len([]) == 0 # пустой список
    assert alg.max_increasing_len([1]) == 1 # список из одного элемента

    assert abs(alg.sqrt_newton(25, 1e-12) - 5.0) <= 1e-12 # высокая точность
    assert abs(alg.sqrt_newton(10**20, 1e-6) - 10**10) <= 1e-6 # большое число
    assert abs(alg.sqrt_newton(0, 1e-6) - 0.0) <= 1e-6 # ноль

    assert alg.second_max([10, 20, 4, 45, 99, 45]) == 45 # два одинаковых вторых больших
    assert alg.second_max([10, 20, 4, 45, 99] * 10**5) == 45 # длинный список
    assert alg.second_max([1]) == None # список из одного элемента
    assert alg.second_max([1, 1]) == float("-inf") # два одинаковых элемента

    assert alg.count_primes_up_to(10**5) == 9592 # большое число
    assert alg.count_primes_up_to(0) == 0 # для нуля
    assert alg.count_primes_up_to(-100) == 0 # отрицательное
    assert alg.count_primes_up_to(10.23) == 4 # дробное
