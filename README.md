# technical-indicators

A **dependency-free** Python library of technical indicators for stock market equities.  
The only requirements are Python's built-in modules — no `pip install` beyond the library itself.

---

## Table of Contents

- [Indicators](#indicators)
- [Building the Wheel](#building-the-wheel)
- [Installing in Another Project](#installing-in-another-project)
- [Usage](#usage)
- [Running the Tests](#running-the-tests)
- [Project Layout](#project-layout)

---

## Indicators

| Function | Description |
|---|---|
| `simple_moving_average(prices, period)` | Simple Moving Average (SMA) |

---

## Building the Wheel

### Prerequisites

You only need Python's standard `build` module (a one-time install):

```bash
pip install build
```

### Build

From the root of the repository:

```bash
python -m build
```

This creates two files inside the `dist/` directory:

```
dist/
├── technical_indicators-0.1.0-py3-none-any.whl   # wheel (preferred)
└── technical_indicators-0.1.0.tar.gz              # source distribution
```

---

## Installing in Another Project

### Option 1 — install directly from the `.whl` file

Copy the `.whl` file into your other project (or reference it by its full path) and run:

```bash
pip install /path/to/technical_indicators-0.1.0-py3-none-any.whl
```

### Option 2 — install from the source directory

If both projects live on the same machine you can install in *editable* mode so
that any changes to `stock-market-signals` are immediately reflected:

```bash
pip install -e /path/to/technical-indicators/
```

### Option 3 — install directly from GitHub

```bash
pip install git+https://github.com/wilsprouse/technical-indicators.git
```

---

## Usage

```python
from technical_indicators import simple_moving_average

# Daily closing prices (oldest → newest)
prices = [10, 11, 12, 13, 14, 15, 16]

# 5-day Simple Moving Average
sma = simple_moving_average(prices, period=5)
print(sma)
# [None, None, None, None, 12.0, 13.0, 14.0]
```

The returned list has the same length as `prices`.  
`None` is used at positions where fewer than `period` data points have been seen.

### Function signature

```python
simple_moving_average(prices: list, period: int) -> list
```

| Parameter | Type | Description |
|---|---|---|
| `prices` | `list[int \| float]` | Prices ordered from **oldest to newest** |
| `period` | `int` | Window size (number of data points to average); must be ≥ 1 |

**Raises**

| Exception | Condition |
|---|---|
| `ValueError` | `period < 1` or `prices` is empty |
| `TypeError` | Any element of `prices` is non-numeric |

---

## Running the Tests

```bash
pip install pytest          # one-time
pytest tests/ -v
```

---

## Project Layout

```
technical-indicators/
├── pyproject.toml                        # build & project metadata
├── LICENSE
├── README.md
├── src/
│   └── technical_indicators/
│       ├── __init__.py                   # public API
│       └── indicators.py                 # indicator implementations
└── tests/
    └── test_indicators.py
```
