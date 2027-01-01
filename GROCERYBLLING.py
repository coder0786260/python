print("=== Grocery Billing Queue ===\n")

# ---------- PART 1: the five counters ----------
low_price = 0
medium_price = 0
high_price = 0
customers_served = 0
total_sale = 0
billing = True

while billing:
    name = input("Enter Customer Name : ")
    item_count = int(input("Please Enter The Number Of Items You Are Purchasing : "))
    if item_count <= 0:
        print("ERROR: please enter a valid number of products you are purchasing")
        continue

    customer_total = 0
    item_number = 1
    while item_number <= item_count:
        item_name = (input("Enter Item Name : "))
        item_price = int(input("Enter Item price : "))
        item_quantity = int(input("Enter Item quantity : "))


    if item_price or item_quantity <= 0:
        print("ERROR : Input value is invalid")
        item_total = item_price * item_quantity
        print("item_name: quantity x price = item_total")
        item_total + customer_total
        item_quantity < 50 = low_price
        item_quantity = 50-100 = medium_price
        item_quantity > 100 = high_price
        item_number + 1

        customers_served + 1
        customer_total + total_sale

        print("Your total comes to : ", {customer_total})
        again = input("Next customer? (yes/no): ")
        if  again != "yes": 
            billing = False
print(f" {customers_served} customers served and {total_sale} total sale ",end="")