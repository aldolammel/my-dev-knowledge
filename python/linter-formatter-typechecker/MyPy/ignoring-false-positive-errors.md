#### Python > Linter, Formatter & Type checker > MyPy
# Ignoring false-positive errors

---

When you face and typing error by MyPy, for example, lay the cursor to the error and way. The hint with the error will pop up:
E.g.
```txt
"Incompatible types in assignment (expression has type 'tuple[tuple[None, _FieldOpts]]') Mypy (assignment)"
```
    
The error type is between parentheses!

Ignoring a specific error type:
```python
something  # type: ignore[operator]
```

Ignoring more than one specific error type:
```python
something  # type: ignore[assignment, misc]
```

Ignoring any error type (NOT RECOMMENDED):
```python
something  # type: ignore
```