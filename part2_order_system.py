# ================================
# Restaurant Menu & Order Management System
#   Author: Pratima Chavan (bitsom_ba_2511746 )
# (part-2 Assignment)
# ================================
# ---Given Data ---(Do not modify)
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}



# ========================================
# Task 1 - Display menu + Basic analysis  
# ========================================

print("\n---MENU---")

# Step:1 get all unique categories
categories = set()
for items in menu.values():
    categories.add(items["category"])

# Step:2 print menu category-wise
for cat in sorted(categories):
    print(f"\n====={cat}=====")
    for name,data in menu.items():
        if data["category"] == cat:
            status="Available" if data ["available"] else "Not Available"
            print(f"{name:15} ₹{data['price']:.2f}  [{status}]")

#================================
# for Menu Statistics
#================================

print("\n--- MENU STATS ---")
print("Total items:",len(menu))

available_count = 0
for item in menu.values():
    if item["available"]:
        available_count += 1
print("Available items:",available_count)

# Find most expensive Item
expensive = max(menu.items(),key=lambda x: x[1]["price"])
print("Most expensive item:",expensive[0],"₹", expensive[1]["price"])

# items cheaper than 150

print("\nItems below ₹150:")
for name, details in menu.items():
    if details["price"] < 150:
        print("-", name, "₹",details["price"]) 

# ================================
# cart logic
# ================================
cart = []


def add_item(name, qty):
    # basic checks
    if name not in menu:
        print("item not found in menu")
        return
    if not menu[name]["available"]:
        print("item currently unavailable")
        return
    if qty <= 0:
        print("invalid qty")
        return

    # check if already present
    for entry in cart:
        if entry["item"] == name:
            entry["quantity"] += qty
            print(f"Updated quantity for {name}")
            return

    # otherwise add new
    cart.append({"item":name,"quantity":qty,"price":menu[name]["price"]})
    print(f"Added {name}")  

def remove_item(name):
    for entry in cart:
        if entry["item"] == name:
            cart.remove(entry)
            print(f"Removed {name}")
            return
    print("item not in cart")

def show_cart():
    print("\nCart now:")
    if not cart:
        print("Cart is empty")
        return
    for c in cart:
        total = c["quantity"] * c["price"]
        print(f"{c['item']:15} x{c['quantity']} ₹{total:.2f}")


# simulations
add_item("Paneer Tikka" , 2)
show_cart()

add_item("Gulab Jamun" , 1)
show_cart()

add_item("Paneer Tikka" , 1) # update
show_cart()

add_item("Mystery Burger" , 1) # invalid
add_item("Chicken Wings" , 1) # unavailable

remove_item("Gulab Jamun")
show_cart()

#----Final bill-----
print("\n=====Bill=====")

subtotal = 0
for c in cart:
    line_total = c["quantity"] * c["price"]
    subtotal += line_total
    print(f"{c['item']:15} x{c['quantity']}  ₹{line_total:.2f}")

gst = subtotal * 0.05
final_amt = subtotal + gst

print("---------------")
print("subtotal:", round(subtotal, 2))
print("GST 5%:", round(gst, 2))
print("Total:", round(final_amt, 2))

# ===============================
# Task 3: Inventory+Deepcopy
# ===============================

import copy 

inventory_backup = copy.deepcopy(inventory)

# test change
inventory["Paneer Tikka"]["stock"] = 50

print("\nCheck deepcopy working:")
print("Current stock:", inventory["Paneer Tikka"])
print("Backup stock :", inventory_backup["Paneer Tikka"])

# restore original
inventory = copy.deepcopy(inventory_backup)

# deduct stock based on cart:
for c in cart:
    name = c["item"]
    qty  = c["quantity"]

    if name in inventory:
        if inventory[name]["stock"] >= qty:
            inventory[name]["stock"] -= qty
        else:
            print(f"Not enough stock for{name}")
            inventory[name]["stock"] = 0

# reorder alerts
print("\n---Reorder Alerts---")
for k, v in inventory.items():
    if v ["stock"] <= v["reorder_level"]:
        print(f"{k} → stock: {v['stock']}(reorder level: {v['reorder_level']})")


# ================================
# Task 4:sales analysis
# ================================

print("\n---DAILY REVENUE---")

rev = {}
for d, orders in sales_log.items():
    total = 0
    for o in orders:
        total += o["total"]
    rev[d] = total
    print(f"{d} : ₹{total:.2f}")

best = max(rev,key=rev.get)
print(f"\nBest day: {best} → ₹{rev[best]:.2f}")

# most ordered item

freq = {}
for orders in sales_log.values():
    for o in orders:
        for it in o ["items"]:
            freq[it] = freq.get(it, 0) +1

top_item = max(freq, key=freq.get)
print(f"Most ordered item:{top_item} ({freq[top_item]} times)")

# add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"],"total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0}
]
print("\nUpdated revenue:")
for d, orders in sales_log.items():
    total = sum(o["total"] for o in orders)
    print(f"{d} : ₹{total:.2f}")

# enumerate all orders
print("\n---All Orders---")

i = 1
for d, orders in sales_log.items():
    for o in orders:
        item = ", ".join(o["items"])
        print(f"{i}. Date: {d} | Order #{o['order_id']} | ₹{o['total']:.2f} | Items: {item}")
        i += 1





