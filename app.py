def total(prices):
    """Sum the charges in prices; refunds (negative prices) are settled separately."""
    return sum(price for price in prices if price > 0)


if __name__ == "__main__":
    assert total([1, 2, 3]) == 6
    assert total([1, -2, 3]) == 4
    print("ok")
