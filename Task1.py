import queue
import time
import random

# створюємо чергу заявок
request_queue = queue.Queue()

# лічильник заявок
request_id = 1

def generate_request():
    """
    Генерує нову заявку та додає її до черги.
    """
    global request_id
    request = f"Заявка №{request_id}"
    print(f"[+] Створено: {request}")
    request_queue.put(request)
    request_id += 1


def process_request():
    """
    Обробляє заявку з черги, якщо вона є.
    """
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[~] Обробка: {request}")
        time.sleep(1)  # імітація часу обробки
        print(f"[✓] Завершено: {request}")
    else:
        print("[!] Черга пуста — немає що обробляти.")


# Головний цикл програми
print("Система обробки заявок запущена. Натисніть Ctrl+C для виходу.\n")

try:
    while True:
        generate_request()
        process_request()
        time.sleep(random.uniform(0.5, 1.5))  # затримка між ітераціями
except KeyboardInterrupt:
    print("\nПрограма завершена користувачем.")
