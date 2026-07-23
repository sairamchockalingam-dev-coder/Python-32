class RomanConverter:
    def __init__(self, value):
        self.value = value

    def to_roman(self):
        if not 1 <= self.value <= 3999:
            raise ValueError("Value must be between 1 and 3999")
        result = []
        numerals = [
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
            (1, "I"),
        ]
        number = self.value
        for value, symbol in numerals:
            count = number // value
            result.append(symbol * count)
            number %= value
        return "".join(result)

if __name__ == "__main__":
    converter = RomanConverter(1994)
    print(converter.to_roman())
