def calculate_total(order, quantity, addon_list):
    Menu = {
        'coffee': 40,
        'tea': 20,
        'sandwich': 70,
        'burger': 100,
        'pasta': 130,
        'pastry': 50
    }
    addons = {
        "biscuit": 20,
        "cookies": 30
    }

    # check valid item
    if order not in Menu:
        return 0, 0, "Invalid item selected"

    base_price = Menu[order]

    # item total
    total = base_price * quantity

    # addons total (per quantity)
    addon_total = 0
    for item in addon_list:
        if item in addons:
            addon_total += addons[item] * quantity

    total += addon_total

    # discount
    discount = 0
    if total > 700:
        discount = total * 0.15
        total -= discount

    return total, discount, None


# ===== User Input =====
order = input("Enter item: ").lower()
quantity = int(input("Enter quantity: "))
addons_input = input("Enter addons (comma separated): ").lower().split(",")

# clean input
addons_input = [a.strip() for a in addons_input if a.strip() != ""]

# function call
total, discount, error = calculate_total(order, quantity, addons_input)

# output
if error:
    print(error)
else:
    print("Total Price:", total)
    print("Discount Applied:", discount)