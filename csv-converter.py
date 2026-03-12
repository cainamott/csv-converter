file_path = 'datapadroes.csv' # necessario ter o csv na mesma pasta para fazer a conversao 

try:
with open(file_path, 'r', encoding='utf-8') as f:
content = f.read()
content = content.replace(",", ";")

with open(file_path, 'w', encoding='utf-8') as f:
f.write(content)
except FileNotFoundError:
print('erorr')
