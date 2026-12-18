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

# Восстановленный гомоморфизм
codes = {
    "a": "2002",
    "b": "21112",
    "c": "31121102",
    "d": "20102",
    "D": "2102",
    "Add": "201112",
    "Mul": "201102",
    "y": "312",
    "z": "321"
}

# Арности символов
# Для переменных при построении дерева
# используем значение 0, поскольку они являются листьями
arity = {
    "a": 0,
    "b": 0,
    "c": 0,
    "d": 0,
    "D": 1,
    "Add": 2,
    "Mul": 2,
    "y": 0,
    "z": 0
}

variables = {"y", "z"}


# Проверка префиксности кодировки
def check_prefix_code():
    for s1, c1 in codes.items():
        for s2, c2 in codes.items():
            if s1 != s2 and c2.startswith(c1):
                return False

    return True


# Декодирование последовательности цифр
# в последовательность исходных символов
def decode_string(encoded):
    result = []
    position = 0

    while position < len(encoded):
        found = False

        for symbol, code in codes.items():

            if encoded.startswith(code, position):
                result.append(symbol)
                position += len(code)
                found = True
                break

        if not found:
            raise ValueError(
                f"Неизвестный код на позиции {position}"
            )

    return result


# Восстановление терма из постфиксной записи
def build_term(symbols):
    stack = []

    for symbol in symbols:

        n = arity[symbol]

        # Константа или переменная
        if n == 0:
            stack.append(symbol)

        # Конструктор ненулевой арности
        else:

            if len(stack) < n:
                raise ValueError(
                    "Недостаточно аргументов"
                )

            # Извлекаем аргументы конструктора
            args = stack[-n:]
            del stack[-n:]

            # Формируем новый терм
            term = symbol + "(" + ", ".join(args) + ")"

            stack.append(term)

    # После обработки должен остаться один терм
    if len(stack) != 1:
        raise ValueError("Некорректный терм")

    return stack[0]


# Обратное кодирование последовательности символов
def encode_symbols(symbols):
    return "".join(codes[symbol] for symbol in symbols)


# 1. Проверка количества конструкторов
constructors = set(codes) - variables

print("1. Проверка ограничений")
print("Количество конструкторов:", len(constructors))
print("Количество переменных:", len(variables))
print("Максимальная арность:", max(arity.values()))

# 2. Проверка префиксности
print("\n2. Проверка кодировки")
print("Префиксная кодировка:", check_prefix_code())

# 3. Декодирование всех правил
print("\n3. Восстановленные правила")

for i, (left, right) in enumerate(rules, 1):

    # Восстанавливаем последовательности символов
    left_symbols = decode_string(left)
    right_symbols = decode_string(right)

    # Восстанавливаем термы
    left_term = build_term(left_symbols)
    right_term = build_term(right_symbols)

    print(f"\nR{i}:")

    print("Постфиксная запись:")
    print(" ".join(left_symbols), "->",
          " ".join(right_symbols))

    print("Термовая запись:")
    print(left_term, "->", right_term)

    # Проверяем совпадение с исходными строками
    left_ok = encode_symbols(left_symbols) == left
    right_ok = encode_symbols(right_symbols) == right

    print("Обратное кодирование:",
          "OK" if left_ok and right_ok else "ERROR")