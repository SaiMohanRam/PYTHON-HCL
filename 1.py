customer = input("Customer Name: ")
product = input("Product: ")
price = float(input("Unit price: "))
qty = int(input("Quantity: "))

subtotal = price * qty
gst = subtotal * 0.18
total = subtotal + gst

print("-" * 32)
print("Customer:", customer)
print(f"{product:<16}{qty:>4} x {price:>8,.2f}")
print(f"{'Subtotal':<20}{subtotal:>12,.2f}")
print(f"{'GST 18%':<20}{gst:>12,.2f}")
print(f"{'TOTAL':<20}{total:>12,.2f}")
print("-" * 32)