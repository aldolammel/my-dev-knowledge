#### Dev concepts
# Functions

---

It's a block of code that is defined independently. It is called by its name and can accept data (arguments) to operate on. It is not associated with any specific object or class.

A standalone function (in Python):
```python
def add_numbers(a, b):
	return a + b
```

---
## When the function is a METHOD:
A method is a function that's defined inside a class and is associated with an object created from that class. Its purpose is to define the behaviors or actions that an object can perform.
Inside this class, you see a method (in Python) because it's defined inside a class and has `self`:
```python
class Dog:
	...
	def barking(self):
		return "Woof, woof, woof!"
```
What is class: [/concepts-dev/oop-class](/concepts-dev/oop-class.md)

---
