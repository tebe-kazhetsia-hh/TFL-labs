# Исходные строки и предполагаемые постфиксные представления термов.
# Коды отдельных символов заранее НЕ задаются.

equations = [
    (("a", "D"), "20022102"),
    (("b",), "21112"),

    (("c", "D"), "311211022102"),
    (("d",), "20102"),

    (("y", "z", "Add", "D"), "3123212011122102"),
    (("y", "D", "z", "D", "Add"),
     "31221023212102201112"),

    (("y", "z", "Mul", "D"), "3123212011022102"),
    (("y", "D", "z", "Mul", "y", "z",
      "D", "Mul", "Add"),
     "31221023212011023123212102201102201112")
]


# Проверяем, не нарушает ли новый код свойство префиксности
def is_valid_code(new_code, codes):

    for existing_code in codes.values():

        if new_code.startswith(existing_code):
            return False

        if existing_code.startswith(new_code):
            return False

    return True


# Рекурсивный поиск кодировки
def search(eq=0, i=0, pos=0, codes=None):

    # Создаем пустой словарь при первом вызове
    if codes is None:
        codes = {}

    # Если обработаны все восемь строк,
    # сохраняем найденное решение
    if eq == len(equations):
        yield codes.copy()
        return

    symbols, encoded = equations[eq]

    # Если все символы текущей строки обработаны
    if i == len(symbols):

        # Проверяем, использована ли вся строка
        if pos == len(encoded):

            # Переходим к следующему уравнению
            yield from search(eq + 1, 0, 0, codes)

        return

    # Текущий символ исходного алфавита
    symbol = symbols[i]

    # Случай 1. Код символа уже известен
    if symbol in codes:

        code = codes[symbol]

        # Проверяем совпадение известного кода с текущим фрагментом строки
        if encoded.startswith(code, pos):

            yield from search(
                eq,
                i + 1,
                pos + len(code),
                codes
            )

        return

    # Случай 2. Код символа еще неизвестен

    # Определяем минимальное количество цифр, необходимое для оставшихся символов
    minimum = sum(
        len(codes[s]) if s in codes else 1
        for s in symbols[i + 1:]
    )

    # Перебираем все допустимые непустые подстроки
    for end in range(pos + 1,
                     len(encoded) - minimum + 1):

        new_code = encoded[pos:end]

        # Отбрасываем варианты, нарушающие префиксность
        if not is_valid_code(new_code, codes):
            continue

        # Временно присваиваем символу новый код
        codes[symbol] = new_code

        # Продолжаем поиск с выбранным кодом
        yield from search(
            eq,
            i + 1,
            end,
            codes
        )

        # Откат: удаляем временное соответствие и проверяем следующий вариант
        del codes[symbol]


# Обратное кодирование последовательности символов
def encode(symbols, codes):

    return "".join(
        codes[symbol] for symbol in symbols
    )

# 1. ПОИСК КОДИРОВКИ

print("1. Поиск кодировки")

solutions = list(search())

print("Количество найденных решений:",
      len(solutions))

# 2. ВЫВОД НАЙДЕННЫХ РЕШЕНИЙ

for number, codes in enumerate(solutions, 1):

    print(f"\nРешение {number}:")

    for symbol, code in codes.items():
        print(f"{symbol:4} -> {code}")

    # 3. ПРОВЕРКА ОБРАТНОГО КОДИРОВАНИЯ

    print("\nПроверка правил:")

    for i in range(0, len(equations), 2):

        left_symbols, original_left = equations[i]
        right_symbols, original_right = equations[i + 1]

        # Кодируем обе части правила
        left = encode(left_symbols, codes)
        right = encode(right_symbols, codes)

        # Сравниваем с исходным условием
        correct = (
            left == original_left
            and right == original_right
        )

        print(f"\nR{i // 2 + 1}:")
        print(left, "=", right)
        print("Проверка:", "OK" if correct else "ERROR")