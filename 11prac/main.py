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

    assert alg.reverse_number(1111111111111111111112) == 2111111111111111111111 # проверка для очень больших чисел
    assert alg.reverse_number(0) == 0 # проверка для нуля
    assert alg.reverse_number(121) == 121 # палиндром

    assert alg.gcd(1, 1) == 1 # проверка для нижнего края
    assert alg.gcd(114124141552435345, 12131231422315) == 5 # проверка на очень больших числах
    assert alg.gcd(19, 13) == 1 # два простых числа

    assert alg.is_prime(18) is False # проверка для не простого числа
    assert alg.is_prime(1_234_567_891) is True # большое простое число
    assert alg.is_prime(0) is False # проверка для нуля
    assert alg.is_prime(-12144242) is False # проверка для отрицательных чисел

    assert alg.fibonacci(123) == 22698374052006863956975682 # проверка для больших значений
    assert alg.fibonacci(0) == 0 # проверка для нуля

    assert alg.max_increasing_len([1, 3, 5, 2, 4] * 1000) == 3 # длинный список
    assert alg.max_increasing_len([1]) == 1 # список, состоящий из одного элемента
    assert alg.max_increasing_len([]) == 0 # пустой список

    assert abs(alg.sqrt_newton(10000000**2, 1e-6) - 10000000.0) <= 1e-6 # проверка для больших чисел
    assert abs(alg.sqrt_newton(100000**2, 1e-12) - 100000.0) <= 1e-12 # с очень высокой точностью
    assert abs(alg.sqrt_newton(1, 1e-6) - 1.0) <= 1e-6 # для единицы
    assert abs(alg.sqrt_newton(10**-20, 1e-6) - 10**-10) <= 1e-6 # для очень маленького числа
    assert abs(alg.sqrt_newton(0, 1e-6) - 0.0) <= 1e-6 # для нуля

    assert alg.second_max([10, 20, 45, 45, 99]) == 45 # два одинаковых вторых максимальных
    assert alg.second_max([1]) is None # для списка, состоящего из одного элемента
    assert alg.second_max([1, 2]) == 1 # для списка, состоящего из двух элементов
    assert alg.second_max([10, 20, 45, 45, 99] * 1000) == 45 # для очень длинного списка
    assert alg.second_max([]) is None # для пустого списка

    assert alg.count_primes_up_to(10**5) == 9592 # для очень широкого диапазона
    assert alg.count_primes_up_to(0) == 0 # для нуля
    assert alg.count_primes_up_to(-10**10) == 0 # для очень маленького значения
    