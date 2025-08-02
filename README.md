# incubate_calc
String Calculator TDD Kata

## Usage

Run the calculator from the command line:

```sh
python StringCalculator.py '<numbers_string>'
```

### Example

```sh
python StringCalculator.py '1,2,3'
# Output: Result: 6
```

Supports custom delimiters:

```sh
python StringCalculator.py '//[;]\n1;2;3'
# Output: Result: 6
```

Negative numbers will raise an error:

```sh
python StringCalculator.py '1,-2,3'
# Output: negatives not allowed -