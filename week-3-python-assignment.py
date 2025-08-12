def calculate_discount(price, discount_percent):
    # Convert whole number percent to decimal (e.g., 20 → 0.2)
    discount_decimal = discount_percent/100
    if discount_decimal >= 0.2: # Check if discount is 20% or more
        discount_amount = price*discount_decimal
        return price - discount_amount
    else: 
        return price
    
    #prompt the user for inpput
price = float(input("Enter the orginal price: "))
discount_percent = float(input("Enter the discount_percent: "))
#final price
final_price = calculate_discount(price, discount_percent)  
print(f"Final price: {final_price}")