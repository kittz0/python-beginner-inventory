inventory = ["twin bed", "twin bed", "headboard", "queen bed", "king bed", "dresser", "dresser", "table", "table", "nightstand", "nightstand", "king bed", "king bed", "twin bed", "twin bed", "sheets", "sheets", "pillow", "pillow"]

# Calculating number of items in inventory

inventory_len = len(inventory)

# Selecting the first item in the inventory

first = inventory[0]

# Selecting the last item in the inventory

last = inventory[-1]

# Selecting items index 2-6, but not including 6

inventory_2_6 = inventory[2:6]

# Selecting first 3 items od inventory

first_3 = inventory[:3]

# Calculating the numbers of "twin bed"

twin_beds = inventory.count("twin bed")

# Removing 5th element

removed_item = inventory.pop(4)

# Adding a new 11th item 

inventory.insert(10, "19th Century Bed Frame")

# Sorting inventory using .sort() method

inventory.sort()
print(inventory)