"""
Модуль для работы с гипотезой Коллатца (сиракузская последовательность)
Вариант 8
"""

from typing import List


def syracuse_sequence(n: int) -> List[int]:
    """
    Возвращает сиракузскую последовательность для заданного N.
    
    Args:
        n (int): Начальное натуральное число
        
    Returns:
        List[int]: Список чисел сиракузской последовательности
        
    Raises:
        ValueError: Если n <= 0
        
    Example:
        >>> syracuse_sequence(3)
        [3, 10, 5, 16, 8, 4, 2, 1]
    """
    if n <= 0:
        raise ValueError("N должно быть натуральным числом (больше 0)")
    
    sequence = [n]
    
    while n != 1:
        if n % 2 == 0:  # четное число
            n = n // 2
        else:  # нечетное число
            n = 3 * n + 1
        sequence.append(n)
    
    return sequence


def syracuse_max(n: int) -> int:
    """
    Находит максимальное число в сиракузской последовательности.
    Не использует встроенную функцию max().
    
    Args:
        n (int): Начальное натуральное число
        
    Returns:
        int: Максимальное число в последовательности
        
    Example:
        >>> syracuse_max(3)
        16
    """
    sequence = syracuse_sequence(n)
    
    # Ручной поиск максимума без использования встроенной функции max
    max_value = sequence[0]
    
    for number in sequence[1:]:
        if number > max_value:
            max_value = number
    
    return max_value


if __name__ == "__main__":
    # Быстрая проверка
    print("Быстрая проверка функций:")
    print(f"syracuse_sequence(3) = {syracuse_sequence(3)}")
    print(f"syracuse_max(3) = {syracuse_max(3)}")