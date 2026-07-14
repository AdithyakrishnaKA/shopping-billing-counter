name= input("enter the item name:")
price=float(input(" price of the item:"))
quantity=int(input("quantity of the item:"))
total=price*quantity
payment_method_name= input("enter the payment method name:")
if payment_method_name=="credit card":
  card_number=int(input("enter the card number:"))
  print(f"total cost={quantity}*{price}=${total}/s")
  print("money succesfully deducted from your credit card")
elif payment_method_name=="money transfer":
  print(f"total cost={quantity}*{price}=${total}/s")
  print("money succesfully deducted from your bank account")
print("thank you for shopping with us")

