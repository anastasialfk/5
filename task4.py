import re

file = open('task_add.txt', 'r', encoding='utf-8')
text = file.read()
file.close()


dates = re.findall(r'(?<!\d)(?:\d{1,2}[-/.]\d{1,2}[-/.]\d{4}|\d{4}[-/.]\d{1,2}[-/.]\d{1,2})(?!\d)', text)


emails = re.findall(r'[A-Za-z0-9._+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}', text)


sites = re.findall(r'(?:https?://|www\.)[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}[^\s]*', text)

print('Даты (' + str(len(dates)) + '):')
for d in dates:
    print('  ', d)
print('Почты (' + str(len(emails)) + '):')
for e in emails:
    print('  ', e)
print('Сайты (' + str(len(sites)) + '):')
for s in sites:
    print('  ', s)
print('Всего найдено:', len(dates) + len(emails) + len(sites), 'из 15')

result = open('task_add_result.txt', 'w', encoding='utf-8')
result.write('Даты:\n' + '\n'.join(dates) + '\n\n')
result.write('Почты:\n' + '\n'.join(emails) + '\n\n')
result.write('Сайты:\n' + '\n'.join(sites) + '\n')
result.close()