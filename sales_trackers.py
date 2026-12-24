total_sales=0.0
order_count=0
highest_order=0.0
lowest_order=None
while True:
    raw_amount=(input("order_amount: ")).strip().lower()
    if raw_amount in ("0", "done"):
       break
    try:
        amount=float(raw_amount)
    except ValueError:
        print("Invalid input. please enter anumber.")  
        continue  
    total_sales=total_sales+amount
    order_count=order_count+1
    if amount>highest_order:
       highest_order=amount
    if lowest_order is None or amount< lowest_order:
        lowest_order=amount   
print("-"*30)
print(f"total orders:{order_count}")
print(f"total sales:{total_sales:.2f}")
if order_count>0:
    average_order=total_sales/order_count
    print(f"average order:{average_order:.2f}")
    print(f"highest order: {highest_order:.2f}")
    print(f"lowest order: {lowest_order:.2f}")

else:
    print("No Orders Today")


