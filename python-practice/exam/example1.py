price = float(input("Enter price: "))

if price >= 100:  
    final_price = price + price * 0.10
else:
    final_price = price

print(f"Final price: {final_price:.2f}")