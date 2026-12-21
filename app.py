def subtotal(lines):
    totals = {}
    for line, count, price in lines:
        if not line or any(type(n) is not int or n < 0 for n in (count, price)):
            raise ValueError("invalid line")
        totals[line] = count * price
    return sum(totals.values())
