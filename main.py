from converter import arabic_to_roman, roman_to_arabic

user_input = input("Введите число (арабское или римское): ")

try:
    if user_input.isdigit():
        print("Римское:", arabic_to_roman(int(user_input)))
    else:
        print("Арабское:", roman_to_arabic(user_input))
except Exception as e:
    print("Ошибка:", e)
