def order_total(qty, unit_price, discount=0.0, gst_rate=0.18):
    """Return the total for one line including GST.

    Args:
        qty: number of units
        unit_price: price per unit in INR
        discount: flat discount in INR
        gst_rate: tax rate as a fraction
    """
    subtotal = qty * unit_price - discount
    return round(subtotal * (1 + gst_rate), 2)


print(order_total(2, 120))
print(order_total(qty=1, unit_price=1999, discount=200))
print(order_total(1, 1999, gst_rate=0.05))
print(order_total.__doc__.splitlines()[6])