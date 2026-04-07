import random

# Product dictionary
products = {
    "Urea": 270,
    "DAP": 1350,
    "Potash": 950,
    "Insecticide": 620,
    "Herbicide": 540
}

cart = []

print("------ AGRO SHOP BILLING SYSTEM ------")

customer = input("Enter Customer Name: ")
bill_no = random.randint(1000, 9999)

while True:
    print("\nAvailable Products:")
    for item, price in products.items():
        print(item, ":", price)

    choice = input("\nEnter product name (or 'done' to finish): ")

    if choice.lower() == "done":
        break

    if choice in products:
        qty = int(input("Enter quantity: "))
        cart.append((choice, qty, products[choice]))
    else:
        print("Product not found!")

# Bill calculation
subtotal = 0
print("\n------ BILL ------")
print("Bill No:", bill_no)
print("Customer:", customer)

for item, qty, price in cart:
    total = qty * price
    subtotal += total
    print(f"{item} x {qty} = ₹{total}")

print("Subtotal:", subtotal)

discount = float(input("Enter discount amount: "))
subtotal -= discount

gst = subtotal * 0.05
final_total = subtotal + gst

print("GST (5%):", gst)
print("Final Amount:", final_total)

# Save to file
filename = f"bill_{bill_no}.txt"
with open(filename, "w") as f:
    f.write("AGRO SHOP BILL\n")
    f.write(f"Bill No: {bill_no}\n")
    f.write(f"Customer: {customer}\n\n")
    for item, qty, price in cart:
        f.write(f"{item} x {qty} = {qty * price}\n")
    f.write(f"\nSubtotal: {subtotal}\n")
    f.write(f"GST: {gst}\n")
    f.write(f"Final Amount: {final_total}\n")

print("\nBill saved as", filename)
