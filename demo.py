"""
Демонстрация работоспособности функций
Показывает примеры из задания и собственные примеры
"""

from collatz import syracuse_sequence, syracuse_max


def main():
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ РАБОТОСПОСОБНОСТИ ФУНКЦИЙ")
    print("Вариант 8: Гипотеза Коллатца")
    print("=" * 60)
    
    # Примеры из задания
    print("\n1. Примеры из задания:")
    print(f"   syracuse_sequence(3) = {syracuse_sequence(3)}")
    print(f"   syracuse_max(3) = {syracuse_max(3)}")
    
    # Собственные примеры
    print("\n2. Собственные примеры:")
    
    test_cases = [
        (1, "Минимальное натуральное число"),
        (2, "Простое четное число"),
        (5, "Небольшое нечетное число"),
        (6, "Четное число, которое становится нечетным"),
        (7, "Нечетное с длинной последовательностью"),
        (10, "Круглое число"),
        (27, "Известное число с длинной последовательностью")
    ]
    
    for n, description in test_cases:
        seq = syracuse_sequence(n)
        max_val = syracuse_max(n)
        length = len(seq)
        
        print(f"\n   N = {n} ({description}):")
        print(f"   • Последовательность: {seq}")
        print(f"   • Длина: {length} шагов")
        print(f"   • Максимум: {max_val}")
        print(f"   • Последние 3 элемента: {seq[-3:]}")
    
    # Проверка обработки ошибок
    print("\n3. Проверка обработки ошибок:")
    invalid_inputs = [0, -5, -100]
    for n in invalid_inputs:
        try:
            syracuse_sequence(n)
        except ValueError as e:
            print(f"   N = {n}: корректно вызвано исключение: {e}")
    
    # Дополнительный анализ
    print("\n4. Дополнительный анализ:")
    print("   Статистика для чисел от 1 до 10:")
    
    print("   ┌──────┬──────────┬──────────┬──────────────────┐")
    print("   │  N   │  Длина   │ Максимум │   Последние 3    │")
    print("   ├──────┼──────────┼──────────┼──────────────────┤")
    
    for n in range(1, 11):
        seq = syracuse_sequence(n)
        max_val = syracuse_max(n)
        length = len(seq)
        last_three = seq[-3:] if length >= 3 else seq
        
        print(f"   │ {n:4} │ {length:8} │ {max_val:8} │ {str(last_three):16} │")
    
    print("   └──────┴──────────┴──────────┴──────────────────┘")
    
    print("\n" + "=" * 60)
    print("Демонстрация завершена!")
    print("=" * 60)


if __name__ == "__main__":
    main()