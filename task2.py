# Лабораторная работа №5. Задание 2. Вариант 10
# Найти все значения в пикселях в файле task2.html
import re

file = open('task2.html', 'r', encoding='utf-8')
html = file.read()
file.close()

# Число (целое или дробное), сразу после которого идет px
pixels = re.findall(r'\d+(?:\.\d+)?px', html)

print('Все значения в пикселях:')
for p in pixels:
    print(p)
print('Всего найдено:', len(pixels))

# те же значения без повторений (для удобства)
unique = sorted(set(pixels))
print()
print('Без повторений:', unique)
print('Уникальных:', len(unique))

result = open('task2_result.txt', 'w', encoding='utf-8')
result.write('Все значения в пикселях (' + str(len(pixels)) + '):\n')
result.write('\n'.join(pixels) + '\n\n')
result.write('Без повторений (' + str(len(unique)) + '):\n')
result.write('\n'.join(unique) + '\n')
result.close()