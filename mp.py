name = input("Customer's name: ")
number = input("Customer's number: ")

item_name = "Pizza"
item_price = 199

item_quantity = int(input("Item quantity: "))

subtotal = item_price * item_quantity
gst = (18 * subtotal) / 100
extra_fees = 50
total_price = subtotal + gst + extra_fees

print("\n" + "-" * 40)
print("          PIZZA STORE")
print("-" * 40)

print("Customer Name  :", name)
print("Customer Number:", number)

print("-" * 40)
print("Item\t\tQty\tPrice")
print("-" * 40)

print(item_name, "\t", item_quantity, "\t", item_price)

print("-" * 40)
print("Subtotal   :", subtotal)
print("GST (18%)  :", gst)
print("Extra Fees :", extra_fees)
print("-" * 40)
print("Total Price:", total_price)
print("-" * 40)