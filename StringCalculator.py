import re
from typing import List

class StringCalculator:
    def __init__(self):
        self._call_count = 0

    def add(self, numbers: str) -> int:
        self._call_count += 1
        if not numbers:
            return 0

        delimiters: List[str] = [',', '\n']

        if numbers.startswith("//"):
            parts = numbers.split('\n', 1)
            custom_delim_section = parts[0][2:]
            numbers = parts[1]
            custom_delims = re.findall(r'\[(.*?)\]', custom_delim_section)
            if custom_delims:
                delimiters = [re.escape(d) for d in custom_delims]
            else:
                delimiters = [re.escape(custom_delim_section)]

        pattern = '|'.join(delimiters)
        num_list = re.split(pattern, numbers)

        result = 0
        negatives = []

        for num_str in num_list:
            if num_str.strip() == '':
                continue
            num = int(num_str)
            if num < 0:
                negatives.append(num)
            if num <= 1000:
                result += num

        if negatives:
            raise ValueError(f"negatives not allowed {', '.join(map(str, negatives))}")
        return result

    def get_called_count(self) -> int:
        return self._call_count

if __name__ == "__main__":
    import sys
    calc = StringCalculator()
    if len(sys.argv) > 1:
        input_str = sys.argv[1]
        try:
            result = calc.add(input_str)
            print(f"Result: {result}")
        except ValueError as e:
            print(e)
    else:
        print("Usage: python StringCalculator.py '<numbers_string>'")
        print("Example: python StringCalculator.py '1,2,3'")