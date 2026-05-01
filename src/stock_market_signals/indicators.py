"""Technical indicators for stock market analysis."""


def simple_moving_average(prices: list, period: int) -> list:
    """Calculate the Simple Moving Average (SMA) for a list of prices.

    The SMA is the unweighted mean of the previous ``period`` data points.
    Values at indices where fewer than ``period`` prices are available are
    returned as ``None``.

    Args:
        prices: A list of numeric price values ordered from oldest to newest.
        period: The number of data points to include in each average (window
            size).  Must be a positive integer.

    Returns:
        A list of the same length as ``prices``.  Each element is the SMA
        over the preceding ``period`` values (inclusive), or ``None`` where
        there are not yet enough data points.

    Raises:
        ValueError: If ``period`` is less than 1.
        ValueError: If ``prices`` is empty.
        TypeError: If ``prices`` contains non-numeric values.

    Example:
        >>> simple_moving_average([1, 2, 3, 4, 5], period=3)
        [None, None, 2.0, 3.0, 4.0]
    """
    if period < 1:
        raise ValueError(f"period must be at least 1, got {period}")
    if not prices:
        raise ValueError("prices must not be empty")

    result = []
    for i, price in enumerate(prices):
        if not isinstance(price, (int, float)):
            raise TypeError(
                f"All prices must be numeric, got {type(price).__name__} at index {i}"
            )
        if i + 1 < period:
            result.append(None)
        else:
            window = prices[i - period + 1 : i + 1]
            result.append(sum(window) / period)

    return result
