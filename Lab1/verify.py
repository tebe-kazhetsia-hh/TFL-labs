from itertools import product

# 1. СИГНАТУРА И КОДИРОВКА

# Арности семи функциональных символов
constructors = {
    "C": 0,
    "0": 0,
    "t": 0,
    "1": 0,
    "D": 1,
    "Add": 2,
    "Mul": 2
}

# Переменные системы переписывания
variables = {"y", "z"}

# Восстановленный гомоморфизм
codes = {
    "C": "2002",
    "0": "21112",
    "t": "31121102",
    "1": "20102",
    "D": "2102",
    "Add": "201112",
    "Mul": "201102",
    "y": "312",
    "z": "321"
}

# 2. СОЗДАНИЕ ТЕРМОВ

C = ("C",)
ZERO = ("0",)
T = ("t",)
ONE = ("1",)

Y = ("y",)
Z = ("z",)


def D(term):
    return ("D", term)


def Add(left, right):
    return ("Add", left, right)


def Mul(left, right):
    return ("Mul", left, right)


# Восстановленные правила TRS
rules = [

    # R1
    (D(C), ZERO),

    # R2
    (D(T), ONE),

    # R3
    (
        D(Add(Y, Z)),
        Add(D(Y), D(Z))
    ),

    # R4
    (
        D(Mul(Y, Z)),
        Add(Mul(D(Y), Z), Mul(Y, D(Z)))
    )
]


# Исходные закодированные правила
original_rules = [
    ("20022102", "21112"),
    ("311211022102", "20102"),
    ("3123212011122102",
     "31221023212102201112"),
    (
        "3123212011022102",
        "31221023212011023123212102201102201112"
    )
]

# 3. ПРОВЕРКА КОРРЕКТНОСТИ ТЕРМОВ

def is_valid_term(term):

    symbol = term[0]
    args = term[1:]

    # Переменная не должна иметь аргументов
    if symbol in variables:
        return len(args) == 0

    # Символ должен принадлежать сигнатуре
    if symbol not in constructors:
        return False

    # Количество аргументов должно соответствовать арности символа
    if len(args) != constructors[symbol]:
        return False

    # Рекурсивно проверяем все аргументы
    return all(is_valid_term(arg) for arg in args)


# Получение множества переменных терма
def get_variables(term):

    symbol = term[0]

    if symbol in variables:
        return {symbol}

    result = set()

    for arg in term[1:]:
        result.update(get_variables(arg))

    return result


# Проверка корректности отдельного правила
def is_valid_rule(left, right):

    # Обе части должны быть корректными термами
    if not is_valid_term(left):
        return False

    if not is_valid_term(right):
        return False

    # Левая часть не может быть отдельной переменной
    if left[0] in variables:
        return False

    # Все переменные правой части должны присутствовать в левой части
    return get_variables(right).issubset(
        get_variables(left)
    )

# 4. ПРОВЕРКА ПРЕФИКСНОСТИ

def is_prefix_code():

    for s1, c1 in codes.items():

        # Пустые коды не допускаются
        if not c1:
            return False

        for s2, c2 in codes.items():

            if s1 != s2 and c2.startswith(c1):
                return False

    return True

# 5. ЛИНЕАРИЗАЦИЯ И ОБРАТНОЕ КОДИРОВАНИЕ

# Преобразование дерева терма в постфиксную последовательность
def linearize(term):

    result = []

    # Сначала обрабатываем аргументы
    for arg in term[1:]:
        result.extend(linearize(arg))

    # Затем добавляем корневой символ
    result.append(term[0])

    return result


# Применение гомоморфизма
def encode(term):

    symbols = linearize(term)

    return "".join(
        codes[symbol] for symbol in symbols
    )

# 6. ПОЛИНОМИАЛЬНАЯ ИНТЕРПРЕТАЦИЯ

def interpret(term, values):

    symbol = term[0]

    # Значение переменной определяется переданным словарем values
    if symbol in variables:
        return values[symbol]

    # Все четыре константы интерпретируются числом 2
    if symbol in {"C", "0", "t", "1"}:
        return 2

    # I(D(x)) = x^2
    if symbol == "D":

        x = interpret(term[1], values)

        return x ** 2

    # I(Add(x, y)) = x + y + 1
    # I(Mul(x, y)) = x + y + 1
    if symbol in {"Add", "Mul"}:

        x = interpret(term[1], values)
        y = interpret(term[2], values)

        return x + y + 1

    raise ValueError("Неизвестный символ")

# 7. ПРОВЕРКА ОГРАНИЧЕНИЙ ВАРИАНТА

print("1. Проверка ограничений")

assert len(constructors) == 7
assert max(constructors.values()) <= 3
assert len(variables) > 0
assert len(rules) == 4

assert set(codes) == (
    set(constructors) | variables
)

print("Количество конструкторов:", len(constructors))
print("Количество переменных:", len(variables))
print("Максимальная арность:", max(constructors.values()))
print("Количество правил:", len(rules))
print("Ограничения: OK")

# 8. ПРОВЕРКА КОРРЕКТНОСТИ ПРАВИЛ

print("\n2. Корректность правил")

for i, (left, right) in enumerate(rules, 1):

    assert is_valid_rule(left, right)

    print(f"R{i}: OK")

# 9. ПРОВЕРКА ПРЕФИКСНОСТИ

print("\n3. Проверка кодировки")

assert is_prefix_code()

print("Префиксная кодировка: True")

# 10. ПРОВЕРКА ОБРАТНОГО КОДИРОВАНИЯ

print("\n4. Обратное кодирование")

for i, (left, right) in enumerate(rules, 1):

    encoded_left = encode(left)
    encoded_right = encode(right)

    original_left, original_right = original_rules[i - 1]

    assert encoded_left == original_left
    assert encoded_right == original_right

    print(f"R{i}: OK")

# 11. ЧИСЛЕННАЯ ПРОВЕРКА ИНТЕРПРЕТАЦИИ

print("\n5. Проверка интерпретации")

# Проверяем значения переменных от 1 до 100 включительно
limit = 100

for i, (left, right) in enumerate(rules, 1):

    min_difference = float("inf")

    # Перебираем все пары значений y и z
    for y, z in product(
        range(1, limit + 1),
        repeat=2
    ):

        values = {
            "y": y,
            "z": z
        }

        # Вычисляем интерпретации обеих частей
        left_value = interpret(left, values)
        right_value = interpret(right, values)

        difference = left_value - right_value

        # Левая часть должна быть строго больше
        assert difference > 0

        # Запоминаем минимальную разность
        min_difference = min(
            min_difference,
            difference
        )

    print(
        f"R{i}: OK, минимальная разность = "
        f"{min_difference}"
    )

# 12. ИТОГОВЫЙ РЕЗУЛЬТАТ

print("\nВсе программные проверки пройдены.")

print(
    "Завершимость обоснована аналитически с помощью полиномиальной интерпретации."
)