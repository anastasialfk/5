import re


file = open('task_add.txt', 'r', encoding='utf-8')
text = file.read()
file.close()


left = r'(?<![A-Za-z0-9])'    
right = r'(?![A-Za-z0-9])'    


date_pattern = left + r'(?:\d{1,2}[-/.]\d{1,2}[-/.]\d{4}|\d{4}[-/.]\d{1,2}[-/.]\d{1,2})' + right
dates = re.findall(date_pattern, text)


file_pattern = left + r'[A-Za-z0-9_()#-]+\.(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]+' + right
files = re.findall(file_pattern, text)


phone_pattern = left + r'\+\d(?:[()-]*\d){9,14}' + right
phones = re.findall(phone_pattern, text)


print('Даты (' + str(len(dates)) + '):')
for d in dates:
    print('  ', d)

print('Названия файлов (' + str(len(files)) + '):')
for f in files:
    print('  ', f)

print('Телефоны (' + str(len(phones)) + '):')
for p in phones:
    print('  ', p)

total = len(dates) + len(files) + len(phones)
print('Всего найдено:', total, 'из 15')


result = open('task_add_result.txt', 'w', encoding='utf-8')
result.write('Даты:\n' + '\n'.join(dates) + '\n\n')
result.write('Названия файлов:\n' + '\n'.join(files) + '\n\n')
result.write('Телефоны:\n' + '\n'.join(phones) + '\n')
result.close()