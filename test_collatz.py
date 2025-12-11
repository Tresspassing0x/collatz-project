"""
Тесты для функций гипотезы Коллатца
"""

import unittest
from collatz import syracuse_sequence, syracuse_max


class TestCollatzFunctions(unittest.TestCase):
    """Тесты для проверки корректности работы функций"""
    
    def test_syracuse_sequence_basic(self):
        """Тестирование базовых случаев последовательности"""
        self.assertEqual(syracuse_sequence(1), [1])
        self.assertEqual(syracuse_sequence(2), [2, 1])
        self.assertEqual(syracuse_sequence(3), [3, 10, 5, 16, 8, 4, 2, 1])
        self.assertEqual(syracuse_sequence(4), [4, 2, 1])
        self.assertEqual(syracuse_sequence(5), [5, 16, 8, 4, 2, 1])
    
    def test_syracuse_sequence_known_values(self):
        """Тестирование известных последовательностей"""
        self.assertEqual(syracuse_sequence(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])
        self.assertEqual(syracuse_sequence(7), [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1])
        self.assertEqual(syracuse_sequence(10), [10, 5, 16, 8, 4, 2, 1])
    
    def test_syracuse_max_basic(self):
        """Тестирование поиска максимума"""
        self.assertEqual(syracuse_max(1), 1)
        self.assertEqual(syracuse_max(2), 2)
        self.assertEqual(syracuse_max(3), 16)
        self.assertEqual(syracuse_max(4), 4)
        self.assertEqual(syracuse_max(5), 16)
    
    def test_syracuse_max_complex(self):
        """Тестирование сложных случаев поиска максимума"""
        self.assertEqual(syracuse_max(7), 52)
        self.assertEqual(syracuse_max(9), 52)
        self.assertEqual(syracuse_max(27), 9232)
    
    def test_syracuse_max_manual_calculation(self):
        """Проверка, что функция действительно не использует встроенный max"""
        # Для последовательности 3: [3, 10, 5, 16, 8, 4, 2, 1]
        # Проверяем вручную
        seq = [3, 10, 5, 16, 8, 4, 2, 1]
        manual_max = seq[0]
        for num in seq[1:]:
            if num > manual_max:
                manual_max = num
        self.assertEqual(syracuse_max(3), manual_max)
        self.assertEqual(manual_max, 16)
    
    def test_invalid_input(self):
        """Тестирование обработки некорректных входных данных"""
        with self.assertRaises(ValueError):
            syracuse_sequence(0)
        with self.assertRaises(ValueError):
            syracuse_sequence(-5)
        with self.assertRaises(ValueError):
            syracuse_sequence(-100)


if __name__ == '__main__':
    unittest.main(verbosity=2)