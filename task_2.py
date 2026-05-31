import random
import scipy.integrate as spi


def f(x):
    return x**2


a = 0  # Нижня межа
b = 2  # Верхня межа


# Метод Монте-Карло


def monte_carlo_integral(f, a, b, n=100_000):
    """
    Обчислює визначений інтеграл методом Монте-Карло.
    Генеруємо n випадкових точок у прямокутнику [a, b] x [0, f_max],
    і рахуємо частку точок, що потрапили під графік.
    """
    f_max = f(b)

    points_under = 0
    for _ in range(n):
        x = random.uniform(a, b)
        y = random.uniform(0, f_max)
        if y <= f(x):
            points_under += 1

    area = (b - a) * f_max * (points_under / n)
    return area


# Обчислення

mc_result = monte_carlo_integral(f, a, b)
quad_result, quad_error = spi.quad(f, a, b)
analytical = (b**3) / 3 - (a**3) / 3

print(f"Метод Монте-Карло:       {mc_result:.6f}")
print(f"Функція quad (SciPy):    {quad_result:.6f}  (похибка: {quad_error:.2e})")
print(f"Аналітично (x³/3):       {analytical:.6f}")
print(f"Відхилення МК від quad:  {abs(mc_result - quad_result):.6f}")
