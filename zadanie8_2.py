y = input('Введите ваше слово: ').lower()
alp = {
    "авеинорст": 1,
    "дклмпу": 2,
    "бгёья": 3,
    "йы": 4,
    "жзхцч": 5,
    "шэю": 8,
    "фщъ": 10
}
s = 0
for i in y:
    for j in alp:
        for k in j:
            if k == i:
                s += alp[j]

print(s)