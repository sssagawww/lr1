import csv
import re

# Задание 1
# with open("task1-en.txt", "r") as file:
#     file1 = file.read()
# words = re.findall(r'\b[a-zA-Z]+e\b', file1)
# numbers = re.findall(r'\(\d+\)', file1)
# print(words)
# print(numbers)


# Задание 2
# with open("task2.html", "r") as file:
#     file2 = file.read()
#
# # Найдем изображения с атрибутом sizes
# imgs = re.findall(r'(?<=sizes=")\d+x\d+', file2)
#
# # Найдем изображения в тегах
# img_from_tags = re.findall(r'<img[^>]*>', file2)
# for img in img_from_tags:
#     # Найдем у них атрибуты длины и ширины
#     width = re.findall(r'(?<=width=")\d+', img)
#     height = re.findall(r'(?<=height=")\d+', img)
#
#     if len(width) == 0 and len(height) == 0:
#         continue
#
#     if len(height) == 0 and len(width) != 0:
#         height = width
#     if len(width) == 0 and len(height) != 0:
#         width = height
#     imgs.append(f'{width[0]}x{height[0]}')
# print(imgs)


# Задание 3
# with open("task3.txt", "r") as file:
#      file3 = file.read()
#
# # Находим данные
# ids = re.findall(r'(?<![^ ])\d+(?![^ ])', file3)
# surnames = re.findall(r'(?<![^ ])[a-zA-Z]+(?![^ ])', file3)
# emails = re.findall(r'(?<![^ ])[^ ]+@[^ ]+\.[^ ]+(?![^ ])', file3)
# dates = re.findall(r'(?<![^ ])\d+-\d+-\d+(?![^ ])', file3)
# sites = re.findall(r'(?<![^ ])http[^ ]+(?![^ ])', file3)
#
# # Объединяем данные
# rows = [['ID', 'Фамилия', 'Электронная почта', 'Дата регистрации', 'Сайт']]
# rows += list(zip(ids, surnames, emails, dates, sites))
#
# # Записываем данные в файл
# with open("data.csv", "w", newline="") as res:
#     writer = csv.writer(res, delimiter=";")
#     writer.writerows(rows)


# Доп задание
with open("task_add.txt", "r") as file:
    file4 = file.read()

# Ищем даты, сначала ДД-ММ-ГГГГ или ММ-ДД-ГГГГ
dates = re.findall(r'(?<!^[a-zA-Z0-9])(?:3[0-1]|[0-2]\d)[./-](?:3[0-1]|[0-2]\d)[./-]\d{4}(?!^[a-zA-Z0-9])', file4)
# Добавляем ГГГГ-ДД-ММ и ГГГГ-ММ-ДД
dates += re.findall(r'(?<!^[a-zA-Z0-9])\d{4}[./-](?:3[0-1]|[0-2]\d)[./-](?:3[0-1]|[0-2]\d)(?!^[a-zA-Z0-9])', file4)
# Ищем файлы
files = re.findall(r'(?<!^[a-zA-Z0-9])[a-zA-Z0-9._()-]+\.[0-9]*[a-zA-Z]+[a-zA-Z0-9._()-]*(?<!^[a-zA-Z0-9])', file4)
# Ищем номера
phones = re.findall(r'(?<!^[a-zA-Z0-9])\+?\d+[(-]?\d{1,3}[)-]?\d{3}-?\d{2}-?\d{2}-?(?<!^[a-zA-Z0-9])', file4)

print(dates)
print(files)
print(phones)
