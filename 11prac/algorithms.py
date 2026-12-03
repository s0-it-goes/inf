
def reverse_number(n):
    """Возвращает целое число n с цифрами в обратном порядке."""
    rev = 0

    while(n > 0):
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    
    return rev

def gcd(a, b):
    """Возвращает наибольший общий делитель чисел a и b (алгоритм Евклида)"""
    while b != 0:
        temp = b
        b = a % b
        a = temp

    return a

def is_prime(n):
<<<<<<< HEAD
    """Проверка числа n на простоту, возвращает True/False"""
=======
<<<<<<< HEAD
=======
    """Проверка числа n на простоту, возвращает True/False"""
>>>>>>> 5785de3 (completed 11prac)
>>>>>>> 9890493eff8d2851fa2f5133c883be3c69556ed2
    if n <= 1:
        return False

    d = 2

    while d**2 <= n:
        if n % d == 0:
            return False

        d += 1

    return True

def fibonacci(n):
    """Возвращает n-ое число из ряда Фибоначчи для n >= 0"""
    if n == 0:
        return 0

    prev = 0
    curr = 1
    i = 1

    while i < n:
        nxt = prev + curr
        prev = curr
        curr = nxt
        i += 1

    return curr

def max_increasing_len(arr):
    """Находит максимальную длину непрерывного строго возрастающего подотрезка arr"""
    if len(arr) == 0:
        return 0

    cur = best = i = 1

    while i < len(arr):
        cur = cur + 1 if arr[i] > arr[i-1] else 1

        best = max(best, cur)

        i += 1

    return best

def sqrt_newton(n, eps=1e-6):
    """Приближённо вычисляет квадратный корень из неотрицательного числа n с заданной точностью eps"""
    if n == 0:
        return 0.0

    x = n / 2

    while abs(x**2 - n) > eps:
        x = 0.5 * (x + n / x)

    return x

def second_max(arr):
    """Принимает список чисел arr и возвращает второй по величине элемент среди различных значений списка"""
    if len(arr) < 2:
        return None

    m1 = m2 = float("-inf")
    i = 0

    while i < len(arr):
        if arr[i] > m1:
            m2 = m1
            m1 = arr[i]
        elif m2 < arr[i] and arr[i] < m1:
            m2 = arr[i]

        i += 1

    return m2

def count_primes_up_to(n):
    """Подсчитывает, сколько простых чисел содержится в диапазоне от 2 до целого числа n включительно"""
    cnt = 0
    num = 2

    while num <= n:
        is_p = True
        d = 2

        while d**2 <= num and is_p:
            if num % d == 0:
                is_p = False

            d += 1

        if is_p:
            cnt += 1

        num += 1

    return cnt


if __name__ == "__main__":
    print("++++++")

        