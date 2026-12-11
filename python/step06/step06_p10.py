# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Keep adding until done

items = []

item = ""

while item.lower() != "done":
    item = input("Item (done to stop): ")
    if item.lower() != "done":
        items.append(item)

print(f"You packed {len(items)} items: ")
for item in items:
    print("-", item)