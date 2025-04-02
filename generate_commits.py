"""
GitHub Contribution Graph Filler
Author: sarjanthecoder
Email: codecrafter2005@gmail.com

Generates a realistic git repo with real code files and backdated commits
spanning 365 days. Run this script, then push to GitHub.
"""

import os
import subprocess
import random
from datetime import datetime, timedelta

# --- Configuration ---
REPO_DIR = r"C:\Users\sarja\Downloads\contribution-graph"
USERNAME = "sarjanthecoder"
EMAIL = "codecrafter2005@gmail.com"
DAYS = 365
MIN_COMMITS = 1
MAX_COMMITS = 5
START_DATE = datetime(2025, 4, 2)

os.chdir(REPO_DIR)

def run_git(*args, env_extra=None):
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    subprocess.run(["git"] + list(args), env=env, capture_output=True, text=True)

def commit_file(filepath, content, message, timestamp):
    dirpath = os.path.dirname(filepath)
    if dirpath and not os.path.exists(dirpath):
        os.makedirs(dirpath, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    run_git("add", filepath)
    run_git("commit", "-m", message, "--quiet",
            env_extra={
                "GIT_AUTHOR_DATE": timestamp,
                "GIT_COMMITTER_DATE": timestamp,
            })

def random_timestamp(date):
    h = random.randint(9, 22)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{date.strftime('%Y-%m-%d')} {h:02d}:{m:02d}:{s:02d}"

# =====================================================
# Real code files with progressive commits
# =====================================================
CODE_FILES = [
    # --- utils/math_helpers.py ---
    ("utils/math_helpers.py", "feat: add basic math utility functions", '''\
# Math Helper Utilities

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b
'''),
    ("utils/math_helpers.py", "feat: add multiply and divide functions", '''\
# Math Helper Utilities

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def divide(a, b):
    """Return the quotient. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
'''),
    ("utils/math_helpers.py", "feat: add power and factorial functions", '''\
# Math Helper Utilities
import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(base, exp):
    """Return base raised to the power of exp."""
    return base ** exp

def factorial(n):
    """Return factorial of n."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    return math.factorial(n)

def sqrt(n):
    """Return square root of n."""
    if n < 0:
        raise ValueError("Cannot compute sqrt of negative number")
    return math.sqrt(n)
'''),

    # --- utils/string_helpers.py ---
    ("utils/string_helpers.py", "feat: add string utility functions", '''\
# String Helper Utilities

def reverse_string(s):
    """Reverse a string."""
    return s[::-1]

def is_palindrome(s):
    """Check if a string is a palindrome."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
'''),
    ("utils/string_helpers.py", "feat: add capitalize and word count helpers", '''\
# String Helper Utilities

def reverse_string(s):
    """Reverse a string."""
    return s[::-1]

def is_palindrome(s):
    """Check if a string is a palindrome."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

def capitalize_words(s):
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())

def word_count(s):
    """Return number of words in a string."""
    return len(s.split())

def truncate(s, length=50):
    """Truncate string to given length with ellipsis."""
    return s[:length] + "..." if len(s) > length else s
'''),

    # --- utils/file_helpers.py ---
    ("utils/file_helpers.py", "feat: add file read/write utilities", '''\
# File Helper Utilities
import os

def read_file(path):
    """Read and return file contents."""
    with open(path, "r") as f:
        return f.read()

def write_file(path, content):
    """Write content to a file."""
    with open(path, "w") as f:
        f.write(content)

def file_exists(path):
    """Check if a file exists."""
    return os.path.exists(path)

def count_lines(path):
    """Count lines in a file."""
    with open(path, "r") as f:
        return sum(1 for _ in f)

def get_file_size(path):
    """Return file size in bytes."""
    return os.path.getsize(path)
'''),

    # --- utils/__init__.py ---
    ("utils/__init__.py", "chore: add utils package init", '''\
# Utils Package
from .math_helpers import add, subtract, multiply, divide
from .string_helpers import reverse_string, is_palindrome
'''),

    # --- algorithms/sorting.py ---
    ("algorithms/sorting.py", "feat: implement bubble sort algorithm", '''\
# Sorting Algorithms

def bubble_sort(arr):
    """Sort array using bubble sort algorithm."""
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
'''),
    ("algorithms/sorting.py", "feat: add selection sort algorithm", '''\
# Sorting Algorithms

def bubble_sort(arr):
    """Sort array using bubble sort algorithm."""
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def selection_sort(arr):
    """Sort array using selection sort algorithm."""
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
'''),
    ("algorithms/sorting.py", "feat: add insertion sort and merge sort", '''\
# Sorting Algorithms

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def insertion_sort(arr):
    """Sort array using insertion sort."""
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    """Sort array using merge sort (recursive)."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)

def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    """Sort array using quick sort."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
'''),

    # --- algorithms/searching.py ---
    ("algorithms/searching.py", "feat: implement linear and binary search", '''\
# Searching Algorithms

def linear_search(arr, target):
    """Find target in array using linear search. Returns index or -1."""
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1

def binary_search(arr, target):
    """Find target in sorted array using binary search. Returns index or -1."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
'''),

    # --- data_structures/stack.py ---
    ("data_structures/stack.py", "feat: implement stack data structure", '''\
# Stack Implementation

class Stack:
    """A simple stack data structure using a Python list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"
'''),

    # --- data_structures/queue.py ---
    ("data_structures/queue.py", "feat: implement queue data structure", '''\
# Queue Implementation
from collections import deque

class Queue:
    """A simple queue data structure using collections.deque."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items.popleft()

    def front(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({list(self._items)})"
'''),

    # --- data_structures/linked_list.py ---
    ("data_structures/linked_list.py", "feat: implement singly linked list", '''\
# Linked List Implementation

class Node:
    """A node in the linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Append a new node to the end."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        """Add a new node to the beginning."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        """Delete the first node with the given data."""
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def to_list(self):
        """Convert linked list to a Python list."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def __len__(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
'''),

    # --- data_structures/binary_tree.py ---
    ("data_structures/binary_tree.py", "feat: implement binary search tree", '''\
# Binary Search Tree Implementation

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    """A basic binary search tree."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)

    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)
'''),

    # --- tests/test_math.py ---
    ("tests/test_math.py", "test: add unit tests for math helpers", '''\
import unittest
import sys
sys.path.insert(0, "..")
from utils.math_helpers import add, subtract, multiply, divide, power, factorial

class TestMathHelpers(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 3), -6)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertAlmostEqual(divide(1, 3), 0.3333, places=3)
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)

    def test_factorial(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)

if __name__ == "__main__":
    unittest.main()
'''),

    # --- tests/test_sorting.py ---
    ("tests/test_sorting.py", "test: add unit tests for sorting algorithms", '''\
import unittest
import sys
sys.path.insert(0, "..")
from algorithms.sorting import bubble_sort, selection_sort, insertion_sort, quick_sort

class TestSorting(unittest.TestCase):
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([3, 1, 2]), [1, 2, 3])
        self.assertEqual(bubble_sort([]), [])

    def test_selection_sort(self):
        self.assertEqual(selection_sort([5, 2, 8, 1]), [1, 2, 5, 8])

    def test_insertion_sort(self):
        self.assertEqual(insertion_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_quick_sort(self):
        self.assertEqual(quick_sort([9, 3, 7, 1, 5]), [1, 3, 5, 7, 9])

if __name__ == "__main__":
    unittest.main()
'''),

    # --- tests/test_data_structures.py ---
    ("tests/test_data_structures.py", "test: add tests for data structures", '''\
import unittest
import sys
sys.path.insert(0, "..")
from data_structures.stack import Stack
from data_structures.queue import Queue
from data_structures.linked_list import LinkedList

class TestStack(unittest.TestCase):
    def test_push_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.pop(), 1)

    def test_empty_stack(self):
        s = Stack()
        self.assertTrue(s.is_empty())
        with self.assertRaises(IndexError):
            s.pop()

class TestQueue(unittest.TestCase):
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        self.assertEqual(q.dequeue(), "a")

class TestLinkedList(unittest.TestCase):
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        self.assertEqual(ll.to_list(), [1, 2, 3])

if __name__ == "__main__":
    unittest.main()
'''),

    # --- scripts/calculator.py ---
    ("scripts/calculator.py", "feat: add interactive calculator script", '''\
# Simple Calculator

def calculate(num1, op, num2):
    """Perform a calculation given two numbers and an operator."""
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b if b != 0 else "Error: Division by zero",
    }
    if op not in operations:
        return "Error: Invalid operator"
    return operations[op](num1, num2)

def main():
    print("=== Simple Calculator ===")
    print("Supported operators: +, -, *, /")
    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operator: ").strip()
        num2 = float(input("Enter second number: "))
        result = calculate(num1, op, num2)
        print(f"Result: {num1} {op} {num2} = {result}")
    except ValueError:
        print("Error: Please enter valid numbers")

if __name__ == "__main__":
    main()
'''),

    # --- scripts/password_generator.py ---
    ("scripts/password_generator.py", "feat: add password generator script", '''\
# Password Generator
import random
import string

def generate_password(length=16, uppercase=True, digits=True, special=True):
    """Generate a random password with configurable complexity."""
    chars = string.ascii_lowercase
    if uppercase:
        chars += string.ascii_uppercase
    if digits:
        chars += string.digits
    if special:
        chars += "!@#$%^&*()-_=+"

    # Ensure at least one character from each selected category
    password = []
    if uppercase:
        password.append(random.choice(string.ascii_uppercase))
    if digits:
        password.append(random.choice(string.digits))
    if special:
        password.append(random.choice("!@#$%^&*()-_=+"))

    remaining = length - len(password)
    password.extend(random.choice(chars) for _ in range(remaining))
    random.shuffle(password)
    return "".join(password)

def main():
    print("=== Password Generator ===")
    length = int(input("Length (default 16): ") or 16)
    count = int(input("How many (default 5): ") or 5)
    print()
    for i in range(count):
        print(f"  {i+1}. {generate_password(length)}")

if __name__ == "__main__":
    main()
'''),

    # --- scripts/todo_app.py ---
    ("scripts/todo_app.py", "feat: add CLI todo application", '''\
# Todo Application
import json
import os
from datetime import datetime

TODO_FILE = "todos.json"

def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)

def add_todo(task):
    todos = load_todos()
    todos.append({
        "task": task,
        "done": False,
        "created": datetime.now().isoformat(),
    })
    save_todos(todos)
    print(f"Added: {task}")

def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos yet!")
        return
    for i, todo in enumerate(todos, 1):
        status = "x" if todo["done"] else " "
        print(f"  [{status}] {i}. {todo['task']}")

def complete_todo(index):
    todos = load_todos()
    if 0 < index <= len(todos):
        todos[index - 1]["done"] = True
        save_todos(todos)
        print(f"Completed: {todos[index-1]['task']}")
    else:
        print("Invalid index")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        list_todos()
    elif sys.argv[1] == "add":
        add_todo(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "done":
        complete_todo(int(sys.argv[2]))
    elif sys.argv[1] == "list":
        list_todos()
    else:
        print("Usage: todo.py [add <task> | done <n> | list]")
'''),

    # --- scripts/json_formatter.py ---
    ("scripts/json_formatter.py", "feat: add JSON formatter utility", '''\
# JSON Formatter Utility
import json
import sys

def format_json(input_str, indent=2):
    """Parse and pretty-print JSON string."""
    try:
        data = json.loads(input_str)
        return json.dumps(data, indent=indent, sort_keys=True)
    except json.JSONDecodeError as e:
        return f"Error: Invalid JSON - {e}"

def format_file(filepath, indent=2):
    """Read a JSON file and return formatted version."""
    with open(filepath, "r") as f:
        content = f.read()
    return format_json(content, indent)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(format_file(sys.argv[1]))
    else:
        print("Usage: json_formatter.py <file.json>")
'''),

    # --- config/settings.py ---
    ("config/settings.py", "chore: add project configuration", '''\
# Project Settings

DEBUG = True
VERSION = "1.0.0"
APP_NAME = "MyProjectsCollection"

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = "app.log"
'''),

    # --- .gitignore ---
    (".gitignore", "chore: add .gitignore", '''\
__pycache__/
*.py[cod]
*.so
.env
venv/
*.log
.DS_Store
todos.json
.vscode/
.idea/
'''),

    # --- requirements.txt ---
    ("requirements.txt", "chore: add requirements.txt", '''\
# Project Dependencies
pytest>=7.0.0
black>=22.0.0
flake8>=5.0.0
mypy>=0.900
'''),
]

# =====================================================
# Filler commit messages (for filling remaining days)
# =====================================================
FILLER_MESSAGES = [
    "docs: update project documentation",
    "chore: clean up unused imports",
    "refactor: improve code readability",
    "fix: resolve minor bug in logic",
    "style: format code with black",
    "docs: add inline comments",
    "chore: update version number",
    "refactor: optimize loop performance",
    "docs: update README with examples",
    "fix: handle edge case in input validation",
    "chore: reorganize file structure",
    "style: fix indentation issues",
    "docs: add docstrings to functions",
    "refactor: extract helper function",
    "fix: correct off-by-one error",
    "chore: remove deprecated code",
    "docs: add usage instructions",
    "refactor: simplify conditional logic",
    "fix: patch null pointer check",
    "style: apply consistent naming convention",
    "docs: document API endpoints",
    "chore: bump dependency versions",
    "refactor: reduce code duplication",
    "fix: handle empty input gracefully",
    "style: remove trailing whitespace",
]

# =====================================================
# Main execution
# =====================================================
print("=" * 50)
print("  GitHub Contribution Graph Generator")
print("=" * 50)

# Step 1: Init repo
print("\n[1/4] Initializing repository...")
run_git("init")
run_git("config", "user.name", USERNAME)
run_git("config", "user.email", EMAIL)

# Create README
with open("README.md", "w", encoding="utf-8") as f:
    f.write("# My Projects Collection\n\n")
    f.write("A repository containing utility scripts, algorithms, and data structures.\n\n")
    f.write("## Structure\n\n")
    f.write("- `utils/` - Helper utilities (math, string, file operations)\n")
    f.write("- `algorithms/` - Sorting and searching algorithms\n")
    f.write("- `data_structures/` - Stack, Queue, LinkedList, BST\n")
    f.write("- `scripts/` - Standalone utility scripts\n")
    f.write("- `tests/` - Unit tests\n")

run_git("add", "README.md")
ts = random_timestamp(START_DATE)
run_git("commit", "-m", "Initial commit: add README", "--quiet",
        env_extra={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts})

# Step 2: Spread real code commits across the year
print("[2/4] Creating real code commits...")
num_real = len(CODE_FILES)
day_step = max(1, DAYS // num_real)

real_commit_days = {}  # day_offset -> True
commit_count = 1

for idx, (filepath, msg, content) in enumerate(CODE_FILES):
    day_offset = min(idx * day_step + random.randint(0, max(1, day_step - 1)), DAYS - 1)
    date = START_DATE + timedelta(days=day_offset)
    ts = random_timestamp(date)
    commit_file(filepath, content, msg, ts)
    real_commit_days[day_offset] = True
    commit_count += 1

print(f"       Created {num_real} real code commits")

# Step 3: Fill remaining days with devlog commits
print("[3/4] Filling remaining days with log commits...")
devlog_path = "devlog.md"
with open(devlog_path, "w", encoding="utf-8") as f:
    f.write("# Development Log\n\n")
    f.write("Daily progress notes and changes.\n\n")

run_git("add", devlog_path)
ts = random_timestamp(START_DATE)
run_git("commit", "-m", "docs: initialize development log", "--quiet",
        env_extra={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts})
commit_count += 1

for day_offset in range(DAYS + 1):
    date = START_DATE + timedelta(days=day_offset)
    
    # Determine how many filler commits for this day
    if day_offset in real_commit_days:
        num_commits = random.randint(0, 3)  # fewer fillers on real-commit days
    else:
        num_commits = random.randint(MIN_COMMITS, MAX_COMMITS)

    for c in range(num_commits):
        msg = random.choice(FILLER_MESSAGES)
        ts = random_timestamp(date)
        date_str = date.strftime("%Y-%m-%d")

        with open(devlog_path, "a", encoding="utf-8") as f:
            f.write(f"- [{date_str}] {msg}\n")

        run_git("add", devlog_path)
        run_git("commit", "-m", msg, "--quiet",
                env_extra={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts})
        commit_count += 1

    # Progress update
    if day_offset % 50 == 0:
        pct = int((day_offset / DAYS) * 100)
        print(f"       Progress: {pct}% ({commit_count} commits)")

print(f"       Done! Total commits: {commit_count}")

# Step 4: Summary
print("\n" + "=" * 50)
print(f"  SUCCESS! {commit_count} commits created")
print("=" * 50)
print()
print("Next steps:")
print("  1. Create a NEW repo on GitHub:")
print("     https://github.com/new")
print(f"     Name it: contribution-graph")
print()
print("  2. Run these commands:")
print(f"     cd {REPO_DIR}")
print("     git branch -M main")
print(f"     git remote add origin https://github.com/{USERNAME}/contribution-graph.git")
print("     git push -u origin main")
print()
print(f"  3. Check your profile: https://github.com/{USERNAME}")
print()
