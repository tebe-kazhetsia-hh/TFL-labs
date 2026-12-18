from collections import Counter
from os.path import commonprefix

# Исходные правила варианта 3
rules = [
    ("20022102", "21112"),
    ("311211022102", "20102"),
    ("3123212011122102", "31221023212102201112"),
    (
        "3123212011022102",
        "31221023212011023123212102201102201112"
    )
]

# Разделяем левые и правые части правил
left = [l for l, r in rules]
right = [r for l, r in rules]
strings = left + right


# Поиск общего суффикса
def common_suffix(strings):
    reversed_strings = [s[::-1] for s in strings]
    return commonprefix(reversed_strings)[::-1]


# 1. Анализ длин правил
print("1. Длины строк")

for i, (l, r) in enumerate(rules, 1):
    print(f"R{i}: {len(l)} -> {len(r)}")
    print(f"Изменение: {len(r) - len(l):+d}")


# 2. Поиск общих фрагментов
print("\n2. Общие префиксы и суффиксы")

print("Суффикс всех левых частей:",
      common_suffix(left))

print("Префикс левых частей R3 и R4:",
      commonprefix(left[2:]))

print("Суффикс левых частей R3 и R4:",
      common_suffix(left[2:]))

print("Префикс правых частей R3 и R4:",
      commonprefix(right[2:]))

print("Суффикс правых частей R3 и R4:",
      common_suffix(right[2:]))


# 3. Поиск различий между R3 и R4
print("\n3. Различия между R3 и R4")

for i, (a, b) in enumerate(
    zip(left[2], left[3]), 1
):
    if a != b:
        print(f"Позиция {i}: {a} -> {b}")


# 4. Частотный анализ подстрок
print("\n4. Частотный анализ")

for length in range(2, 6):
    counter = Counter()

    for s in strings:
        for i in range(len(s) - length + 1):
            counter[s[i:i + length]] += 1

    print(f"\nПодстроки длины {length}:")

    for fragment, count in counter.most_common(5):
        print(f"{fragment}: {count}")


# 5. Проверка гипотезы о разделителе
print("\n5. Разбиение по символу 2")

for i, (l, r) in enumerate(rules, 1):
    print(f"R{i}:")
    print(l.replace("2", "|"))
    print(r.replace("2", "|"))


# 6. Подсчет количества двоек
print("\n6. Количество символов 2")

for i, (l, r) in enumerate(rules, 1):
    print(f"R{i}: {l.count('2')} -> {r.count('2')}")