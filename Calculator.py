import re

class StringCalculator:
    def add(self, numbers: str) -> int:
        if numbers == "":
            return 0

        delimiter = None
        if numbers.startswith("//"):
            parts = numbers.split("\n", 1)
            delimiter = parts[0][2:]   # e.g. //; -> ;
            numbers = parts[1]

        if delimiter is None:
            parts = filter(None, re.split(",|\n", numbers))
        else:
            parts = filter(None, numbers.split(delimiter))

        parts = list(parts)  # convert to list so we can check negatives
        negatives = [num for num in parts if int(num) < 0]

        if negatives:
            raise ValueError(f"negatives not allowed: {', '.join(negatives)}")

        return sum(int(num) for num in parts)

