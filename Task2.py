from collections import deque

def is_palindrome(text):
    # нормалізація рядка: нижній регістр, прибираємо пробіли та неалфавітні символи
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())

    # створення двосторонньої черги
    d = deque(cleaned)

    # порівняння символів з обох кінців
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False  # якщо символи не збігаються — не паліндром
    return True  # якщо всі символи збіглися


# Приклади перевірки
print(is_palindrome("Step on no pets"))              # True
print(is_palindrome("Hello world"))                  # False
