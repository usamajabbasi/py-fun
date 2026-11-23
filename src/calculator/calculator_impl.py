import math
import numbers
import re


class Calculator:
    """
    Singleton calculator for arithmetic and prime factorization.
    """

    _instance = None

    _words = {
        "zero": 0, "null": 0, "cero": 0, "ноль": 0, "零": 0,
        "one": 1, "eins": 1, "uno": 1, "один": 1, "一": 1,
        "two": 2, "zwei": 2, "dos": 2, "два": 2, "二": 2,
        "three": 3, "drei": 3, "tres": 3, "три": 3, "三": 3,
        "four": 4, "vier": 4, "cuatro": 4, "четыре": 4, "四": 4,
        "five": 5, "fünf": 5, "fuenf": 5, "cinco": 5, "пять": 5, "五": 5,
        "six": 6, "sechs": 6, "seis": 6, "шесть": 6, "六": 6,
        "seven": 7, "sieben": 7, "siete": 7, "семь": 7, "七": 7,
        "eight": 8, "acht": 8, "ocho": 8, "восемь": 8, "八": 8,
        "nine": 9, "neun": 9, "nueve": 9, "девять": 9, "九": 9,
        "ten": 10, "zehn": 10, "diez": 10, "десять": 10, "十": 10,
    }

    _roman_pattern = re.compile(
        r"^(?=[MDCLXVI]+\Z)M{0,3}(CM|CD|D?C{0,3})"
        r"(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$",
        re.IGNORECASE,
    )

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        pass

    @classmethod
    def _parse_roman(cls, text):
        if not cls._roman_pattern.fullmatch(text):
            return None

        values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        upper = text.upper()
        for index, symbol in enumerate(upper):
            value = values[symbol]
            if index + 1 < len(upper) and value < values[upper[index + 1]]:
                total -= value
            else:
                total += value
        return total

    @classmethod
    def _number(cls, value):
        if value is None:
            return 0
        if isinstance(value, numbers.Real):
            return value
        if not isinstance(value, str):
            return 0

        text = value.strip()
        if not text:
            return 0

        lower = text.lower()
        if lower in cls._words:
            return cls._words[lower]

        try:
            if re.fullmatch(r"[+-]?\d+", text):
                return int(text)
            if re.fullmatch(r"[+-]?(?:\d+\.\d*|\.\d+)", text):
                return float(text)
        except (TypeError, ValueError):
            pass

        roman = cls._parse_roman(text)
        return roman if roman is not None else 0

    def add(self, a, b):
        return self._number(a) + self._number(b)

    def sub(self, a, b):
        return self._number(a) - self._number(b)

    def mul(self, a, b):
        return self._number(a) * self._number(b)

    def div(self, a, b):
        divisor = self._number(b)
        if divisor == 0:
            return float("inf")
        return float(self._number(a) / divisor)

    def factorize(self, n):
        value = self._number(n)
        if isinstance(value, numbers.Real) and not isinstance(value, bool):
            if not math.isfinite(value) or not float(value).is_integer():
                raise ValueError("A factorization value must be a whole number")
            value = int(value)
        else:
            raise ValueError("A factorization value must be a whole number")

        if value < 0:
            raise ValueError("A factorization value cannot be negative")
        if value < 2:
            return []

        factors = []
        while value % 2 == 0:
            factors.append(2)
            value //= 2

        factor = 3
        while factor * factor <= value:
            while value % factor == 0:
                factors.append(factor)
                value //= factor
            factor += 2

        if value > 1:
            factors.append(value)
        return factors