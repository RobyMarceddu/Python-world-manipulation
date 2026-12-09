# Python-world-manipulation
manipulating strings with Python

## What is it about
A small, educational Python script inspired by tools like **John the Ripper**, created
for the study of **string manipulation** in Python.

Starting from one base word (for example `python`), the script generates many
re-written versions of it (`PYTHON`, `Python`, `pyth0n`, `python2025`, `nohtyp`, ...)
and, for each one, it **shows which string method produced it**. The goal is purely
to learn how Python string methods work — there are **no hashes, no real passwords
and no cracking**, just text being transformed.

String methods and concepts practised:

| Technique | String method / concept | Example |
|---|---|---|
| Upper / lower case | `.lower()` `.upper()` `.capitalize()` `.title()` `.swapcase()` | `PYTHON`, `Python` |
| Adding numbers / years | concatenation with `+` | `python123`, `python2025` |
| Leet speak | `.replace()` (a→@, e→3, o→0, i→1, s→5) | `pyth0n` |
| Slicing | `[start:end]`, `[::-1]` | `nohtyp`, `pyt`, `hon` |
| Cleaning the input | `.strip()` | removes spaces |

The comments inside the script are written in **Italian**, step by step, so it can be
read as a recap of a string-methods lesson.

## How to use
Requires Python 3.

```bash
python3 varianti_stringhe.py
```

Then type a base word when prompted (e.g. `python`) and the script prints the list of
variants, each one labelled with the string method that created it.
