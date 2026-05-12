import re

# --- ЗАДАНИЕ 1 ---
def task1():
    print("--- Задание 1 ---")
    try:
        with open('task1_ru.txt', 'r', encoding='utf-8') as f:
            content = f.read()
            
            # Регулярные выражения для Варианта 1:
            # 1. Слова от 3 до 5 букв
            # 2. Числа больше 3 знаков
            patterns = [r'\b\w{3,5}\b', r'\b\d{4,}\b']
            
            for p in patterns:
                results = re.findall(p, content)
                print(f"Найдено по шаблону '{p}': {results[:10]}...") # Вывод первых 10
    except FileNotFoundError:
        print("Файл task1_ru.txt не найден")

# --- ЗАДАНИЕ 2 ---
def task2():
    print("\n--- Задание 2 ---")
    try:
        with open('task2.html', 'r', encoding='utf-8') as f:
            content = f.read()
            
            # Регулярное выражение для Варианта 1:
            # Открывающие теги без повторений
            tags = re.findall(r'<([a-z1-6]+)[\s>]', content.lower())
            unique_tags = sorted(set(tags))
            
            print(f"Уникальные открывающие теги: {unique_tags}")
    except FileNotFoundError:
        print("Файл task2.html не найден")

# --- ЗАДАНИЕ 3 (Парсинг в CSV) ---
import csv

def task3():
    print("\n--- Задание 3 ---")
    try:
        with open('task3.txt', 'r', encoding='utf-8') as f:
            content = f.read()

        # Паттерны для поиска данных
        ids = re.findall(r'\b\d{1,5}\b', content)
        surnames = re.findall(r'\b[А-ЯЁ][а-яё]+\b', content)
        emails = re.findall(r'[\w.-]+@[\w.-]+\.\w+', content)
        dates = re.findall(r'\d{2}[./-]\d{2}[./-]\d{4}', content)
        sites = re.findall(r'https?://[^\s,]+', content)

        # Сборка данных в таблицу
        rows = zip(ids, surnames, emails, dates, sites)

        with open('result.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Фамилия', 'Email', 'Дата регистрации', 'Сайт'])
            writer.writerows(rows)
            
        print("Данные успешно сохранены в result.csv")
    except Exception as e:
        print(f"Ошибка в задании 3: {e}")

if __name__ == "__main__":
    task1()
    task2()
    task3()
