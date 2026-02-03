def arabic_to_roman(number: int) -> str:
    if not (1 <= number <= 3999):
        raise ValueError("Число должно быть от 1 до 3999")

    roman_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]

    result = ""
    for value, symbol in roman_map:
        while number >= value:
            result += symbol
            number -= value
    return result


def roman_to_arabic(roman: str) -> int:
    values = {"I": 1, "V": 5, "X": 10, "L": 50,
              "C": 100, "D": 500, "M": 1000}

    total = 0
    prev = 0
    for char in reversed(roman.upper()):
        value = values[char]
        total += -value if value < prev else value
        prev = value
    return total
