# Backtracking in Python

Choose k positions by growing a partial solution and undoing each choice.

## Worked test case

```python
import unittest
from solution import combinations

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(combinations([1, 2, 3], 2), [[1, 2], [1, 3], [2, 3]])
```

## Big O complexity

For 0 ≤ k ≤ n, O((k + 1) × C(n,k)) time and output space, with O(k + 1) auxiliary stack and path space.

## Run the tests

```sh
python3 -m unittest -v
```
