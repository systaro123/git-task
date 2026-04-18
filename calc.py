# Автор: Сергей Староверов

import math

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def sqrt(x):
    return math.sqrt(x)


if __name__ == "__main__":
    print("Простой калькулятор запущен.")
    print(f"2 + 2 = {add(2, 2)}")
    print(f"2 - 2 = {subtract(2, 2)}")
    print(f"2 * 2 = {multiply(2, 2)}")
    print(f"sqrt(2) = {sqrt(2)}")
