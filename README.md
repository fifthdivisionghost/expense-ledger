<div align="center">

# 💸 Expense Ledger

**Tracks expenses in a plain text file and prints a category report with percentage shares.**

<a href="https://github.com/fifthdivisionghost/expense-ledger/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/expense-ledger/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-4ade80?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-4ade80?style=flat-square">

<img src="assets/demo.svg" alt="Expense Ledger running in a terminal">

</div>

## ✨ Features

- Appends each expense to a text file you can open and read
- Category totals with percentage shares, biggest first
- Reports damaged lines by number instead of crashing

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/expense-ledger.git
cd expense-ledger
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Append mode` · `with blocks` · `raise and except` · `Accumulators` · `f-string alignment`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`ledger.py`](ledger.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_ledger.py`](test_ledger.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
