# Приводим таблицу в порядок
import re

file = open('task3.txt', 'r', encoding='utf-8')
text = file.read()
file.close()

# ID - целое число, которое стоит отдельно (с пробелами вокруг)
ids = re.findall(r'(?<!\S)\d+(?!\S)', text)

# Фамилия - отдельное слово из латинских букв
surnames = re.findall(r"(?<!\S)[A-Za-z'-]+(?!\S)", text)

# Электронная почта: имя@домен.зона
emails = re.findall(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', text)

# Дата регистрации в формате ГГГГ-ММ-ДД
dates = re.findall(r'(?<!\S)\d{4}-\d{2}-\d{2}(?!\S)', text)

# Сайт - ссылка, которая начинается с http:// или https://
sites = re.findall(r'(?<!\S)https?://\S+', text)

print('Найдено ID:', len(ids))
print('Найдено фамилий:', len(surnames))
print('Найдено почт:', len(emails))
print('Найдено дат:', len(dates))
print('Найдено сайтов:', len(sites))

# Записи идут друг за другом, в каждой есть по одному полю каждого вида,
# поэтому n-й ID, n-я фамилия, n-я почта и т.д. относятся к одному человеку.
# Заодно проверяем, что везде найдено одинаковое количество.
if len(ids) == len(surnames) == len(emails) == len(dates) == len(sites):
    print('Количество совпадает, собираем таблицу')
else:
    print('Внимание: количество полей разное, проверьте регулярные выражения!')

# записываем таблицу в csv (разделитель ; чтобы файл нормально открывался в Excel)
out = open('task3_result.csv', 'w', encoding='utf-8-sig')
out.write('ID;Фамилия;Почта;Дата регистрации;Сайт\n')
for i in range(len(ids)):
    out.write(ids[i] + ';' + surnames[i] + ';' + emails[i] + ';' + dates[i] + ';' + sites[i] + '\n')
out.close()

print('Первые 5 строк:')
for i in range(5):
    print(ids[i], surnames[i], emails[i], dates[i], sites[i])