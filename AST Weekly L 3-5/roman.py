ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000
}

VALID_SUBTRACTIVE_PAIRS = {
    "IV",
    "IX",
    "XL",
    "XC",
    "CD",
    "CM"
}


def convert(number: str) -> int:

    if not isinstance(number, str):
        raise ValueError("Roman numeral must be a string")

    if number == "":
        raise ValueError("Roman numeral cannot be empty")

    for symbol in number:
        if symbol not in ROMAN_VALUES:
            raise ValueError("Invalid Roman numeral")

    total = 0
    i = 0

    while i < len(number):

        current_value = ROMAN_VALUES[number[i]]

        if i + 1 < len(number):
            next_value = ROMAN_VALUES[number[i + 1]]

            if current_value < next_value:

                pair = number[i:i + 2]

                if pair not in VALID_SUBTRACTIVE_PAIRS:
                    raise ValueError("Invalid Roman numeral")

                total += next_value - current_value
                i += 2
                continue

        total += current_value
        i += 1

    # Check that the Roman numeral is written correctly
    if int_to_roman(total) != number:
        raise ValueError("Invalid Roman numeral")

    return total


def int_to_roman(number: int) -> str:

    values = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]

    result = ""

    for value, symbol in values:
        while number >= value:
            result += symbol
            number -= value

    return result