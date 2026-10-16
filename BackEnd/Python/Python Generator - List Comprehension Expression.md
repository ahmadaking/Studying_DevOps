# list comprehensions
==**Python list comprehensions provide a compact, expressive way to create new lists from existing iterables**==. They replace verbose `for` loops, making your code cleaner, faster, and more "Pythonic".
🛠️ Basic Syntax

The general formula consists of an expression followed by a `for` loop inside square brackets: [1](https://www.youtube.com/watch?v=dW0m93sU0eg&t=54), [2](https://earthdatascience.org/courses/intro-to-earth-data-science/write-efficient-python-code/loops/list-comprehensions)

python

```
new_list = [expression for item in iterable]
```

Use code with caution.

- **`expression`**: The operation or value to add to the new list.

- **`item`**: The current element being evaluated.

- **`iterable`**: Any collection like a list, string, tuple, or `range()`. [[1](https://www.geeksforgeeks.org/python/python-list-comprehension/), [2](https://www.w3schools.com/python/python_lists_comprehension.asp)]

Comparison: Traditional Loop vs. List Comprehension

If you want to square a sequence of numbers: [1](https://mimo.org/glossary/python/list-comprehension), [2](https://www.geeksforgeeks.org/python/python-list-comprehension/)

| Traditional `for` Loop                                                                                | List Comprehension                                                           |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `python<br>squares = []<br>for x in range(1, 6):<br> squares.append(x**2)<br># [1, 4, 9, 16, 25]<br>` | `python<br>squares = [x**2 for x in range(1, 6)]<br># [1, 4, 9, 16, 25]<br>` |

---

🎛️ Adding Conditionals (Filtering & If-Else)

You can inject conditional logic inside the brackets to filter elements or change values dynamically. [1](https://earthdatascience.org/courses/intro-to-earth-data-science/write-efficient-python-code/loops/list-comprehensions), [2](https://www.geeksforgeeks.org/python/python-list-comprehension/)

1. Filtering with `if` (Placed at the End)

The `if` condition filters out items that do not meet the criteria. [1](https://www.w3schools.com/python/python_lists_comprehension.asp), [2](https://www.geeksforgeeks.org/python/python-list-comprehension/)

python

```
# Extract only even numbers
numbers = [1, 2, 3, 4, 5, 6]
evens = [x for x in numbers if x % 2 == 0]
# Output: [2, 4, 6]
```

Use code with caution.

2. Transforming with `if-else` (Placed at the Beginning)

If you want to modify values depending on a condition, the `if-else` ternary operator must come **before** the `for` statement. [1](https://towardsdatascience.com/understanding-list-comprehensions-in-python-6de57e26631c/), [2](https://earthdatascience.org/courses/intro-to-earth-data-science/write-efficient-python-code/loops/list-comprehensions)

python

```
# Label numbers as Even or Odd
numbers = [1, 2, 3, 4]
labels = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
# Output: ['Odd', 'Even', 'Odd', 'Even']
```

Use code with caution.

🌀 Advanced: Nested Loops

List comprehensions can accommodate multiple `for` clauses to flatten lists or create permutations. They execute from left to right, mirroring the structure of standard nested loops. [1](https://www.facebook.com/PythonDvz/posts/stop-writing-python-like-its-legacy-java-or-c-if-you-are-still-initializing-empt/1580656727434358/), [2](https://towardsdatascience.com/understanding-list-comprehensions-in-python-6de57e26631c/)

python

```
# Flattening a 2D matrix into a 1D list
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
# Output: [1, 2, 3, 4, 5, 6]
```


⚠️ When _Not_ to Use Them

While efficient, prioritize code readability: [1](https://earthdatascience.org/courses/intro-to-earth-data-science/write-efficient-python-code/loops/list-comprehensions), [2](https://www.facebook.com/PythonDvz/posts/stop-writing-python-like-its-legacy-java-or-c-if-you-are-still-initializing-empt/1580656727434358/)

- **Too Complex:** Avoid nesting multiple loops or conditions in one line. If it is hard to read, stick to a normal loop. [1](https://earthdatascience.org/courses/intro-to-earth-data-science/write-efficient-python-code/loops/list-comprehensions)

- **Memory Concerns:** List comprehensions generate the full list in memory immediately. For huge datasets (e.g., millions of items), use **Generator Expressions** instead—by replacing `[]` with `()`—to stream values lazily. [1](https://realpython.com/list-comprehension-python/), [2](https://towardsdatascience.com/list-comprehensions-in-python-explained-294a464b5245/)


# Python Generator Expression
A [Python Generator Expression](https://realpython.com/ref/glossary/generator-expression/)  is a compact way to create an iterator that yields values one at a time using `(expression for item in iterable if condition)` syntax. [1](https://realpython.com/ref/glossary/generator-expression/), [2](https://www.serveracademy.com/blog/python-generator-expressions-guide), [3](https://coddy.tech/learn/courses/python_iterators/generator_expressions)

Key Features

- **Lazy Evaluation**: Values are calculated and delivered only when requested (e.g., via `next()` or a `for` loop) rather than all at once. [1](https://coddy.tech/learn/courses/python_iterators/generator_expressions), [2](https://www.serveracademy.com/blog/python-generator-expressions-guide)

- **Memory Efficient**: Unlike list comprehensions, they do not store the entire dataset in RAM, making them ideal for large files or infinite streams. [1](https://www.geeksforgeeks.org/python/generator-expressions/), [2](https://coddy.tech/learn/courses/python_iterators/generator_expressions)

- **Single-Use**: Once a generator expression is exhausted, it cannot be reused; you must create a new one. [1](https://www.youtube.com/watch?v=QyDJ69Yqn14), [2](https://coddy.tech/learn/courses/python_iterators/generator_expressions)

- **Parentheses Syntax**: They look like list comprehensions but use round parentheses `()` instead of square brackets `[]`. [1](https://coddy.tech/learn/courses/python_iterators/generator_expressions), [2](https://www.geeksforgeeks.org/python/generator-expressions/)

---

Syntax & Example

python

```
# List comprehension (builds a full list in memory)
squares_list = [x**2 for x in range(5)]

# Generator expression (returns a generator object)
squares_gen = (x**2 for x in range(5))

print(next(squares_gen))  # Output: 0
print(next(squares_gen))  # Output: 1
```

Use code with caution.

---

List Comprehension vs. Generator Expression

|Feature|List Comprehension|Generator Expression|
|---|---|---|
|**Syntax**|`[expr for item in iterable]`|`(expr for item in iterable)`|
|**Memory**|Stores all items in memory|Yields one item at a time|
|**Reusability**|Can be looped over multiple times|Can be iterated through only once|
|**Best Used For**|Small-to-medium collections you need to index or reuse|Large datasets, streaming, or single-pass operations|




ثم اكتب اختبارات للحالات التالية:

| الحالة                      | النتيجة المتوقعة |
| --------------------------- | ---------------- |
| السعر 1,000,000 والعمولة 5% | 50,000           |
| السعر صفر                   | صفر              |
| السعر سالب                  | Exception        |
| العمولة 110%                | Exception        |
| السعر نص بدل رقم            | Exception        |
