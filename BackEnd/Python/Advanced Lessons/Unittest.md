The standard Python **`unittest.TestCase`** class provides a comprehensive set of assertion methods to validate different types of conditions. All of these methods accept an optional string parameter `msg=None` at the end, which will display a custom error message if the test fails. [[1](https://docs.python.org/3/library/unittest.html), [2](https://www.pythontutorial.net/python-unit-testing/python-unittest-assert/)]

Here is a categorized reference list of the most common `unittest` assertion types:

1. Basic Value & Identity Checks

These are the foundational assertions used to verify matching data, states, and memory addresses. [[1](https://www.pythontutorial.net/python-unit-testing/python-unittest-assert/)]

|Method|What it checks|Python Syntax Equivalent|
|---|---|---|
|**`self.assertEqual(a, b)`**|`a` and `b` have the same value|`a == b`|
|**`self.assertNotEqual(a, b)`**|`a` and `b` do not have the same value|`a != b`|
|**`self.assertTrue(x)`**|The condition evaluates to True|`bool(x) is True`|
|**`self.assertFalse(x)`**|The condition evaluates to False|`bool(x) is False`|
|**`self.assertIs(a, b)`**|Both variables reference the same exact object|`a is b`|
|**`self.assertIsNot(a, b)`**|Variables point to different objects|`a is not b`|
|**`self.assertIsNone(x)`**|The variable explicitly equals `None`|`x is None`|
|**`self.assertIsNotNone(x)`**|The variable is not `None`|`x is not None`|

---

2. Collection & Membership Checks

Use these to verify if lists, dictionaries, strings, or sets contain specific elements, or to check object types. [[1](https://understandingdata.com/posts/list-of-python-assert-statements-for-unit-tests/), [2](https://www.pythontutorial.net/python-unit-testing/python-unittest-assert/)]

|Method|What it checks|Python Syntax Equivalent|
|---|---|---|
|**`self.assertIn(a, b)`**|Element `a` exists inside container `b`|`a in b`|
|**`self.assertNotIn(a, b)`**|Element `a` does not exist inside container `b`|`a not in b`|
|**`self.assertIsInstance(a, b)`**|Object `a` is an instance of class/type `b`|`isinstance(a, b)`|
|**`self.assertNotIsInstance(a, b)`**|Object `a` is not an instance of class `b`|`not isinstance(a, b)`|

---

3. Mathematical & Comparative Checks

These methods are useful for numeric boundaries or dealing with floating-point math quirks. [[1](https://kapeli.com/cheat_sheets/Python_unittest_Assertions.docset/Contents/Resources/Documents/index), [2](https://www.pythontutorial.net/python-unit-testing/python-unittest-assert/)]

|Method|What it checks|Python Syntax Equivalent|
|---|---|---|
|**`self.assertGreater(a, b)`**|`a` is strictly greater than `b`|`a > b`|
|**`self.assertGreaterEqual(a, b)`**|`a` is greater than or equal to `b`|`a >= b`|
|**`self.assertLess(a, b)`**|`a` is strictly less than `b`|`a < b`|
|**`self.assertLessEqual(a, b)`**|`a` is less than or equal to `b`|`a <= b`|
|**`self.assertAlmostEqual(a, b)`**|Safe floating-point equality (ignores minor precision errors)|`round(a-b, 7) == 0`|

---

4. Exception Checks

To verify that your code safely throws errors under invalid input conditions, use a context manager: [[1](https://www.youtube.com/watch?v=j67rbzSrLBM)]

python

```
# Verifies that code inside the block raises a ValueError
with self.assertRaises(ValueError):
    int("not_a_number")
```

Use code with caution.

---

💡 Pro-Tip for Specialized Collections

While `assertEqual` works for lists and dictionaries, `unittest` includes hidden type-specific versions like **`self.assertListEqual()`**, **`self.assertDictEqual()`**, and **`self.assertSetEqual()`**. If you use these directly, the test failure report will show a precise, color-coded cryptographic difference (diff) highlighting exactly which element inside your collection caused the mismatch. [[1](https://stackoverflow.com/questions/36648739/how-to-compare-two-lists-of-objects-with-an-assert-using-unittest-module-in-pyth), [2](https://devrecall.com/learn/unittest/unittest-basics-testcase-assertions-fixtures)]