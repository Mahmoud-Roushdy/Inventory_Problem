"""
Regarding the inventory problem we discussed,
my approach was to combine the two lists, 
convert each dictionary into a tuple, 
and use a set to remove duplicates.
"""
inventory_a = [
    {"hostname":"sw01"},
    {"hostname":"sw02"}
]

inventory_b = [
    {"hostname":"sw02"},
    {"hostname":"sw03"}
]  
invetnory_ab = inventory_a + inventory_b

inventoryab_set = set()

for item in invetnory_ab:
    tupled_item = tuple(item.items())
    inventoryab_set.add(tupled_item)
not_dublicated_list = list(inventoryab_set)


print(not_dublicated_list) # {(('hostname', 'sw03'),), (('hostname', 'sw02'),), (('hostname', 'sw01'),)}

##########################
#Below is another algorithm: just iterate through the list and remove the duplicated items.

inventoryab = inventory_a + inventory_b

#Iterate through the collected list and remove duplicate items.
for i in range(len(inventoryab)):
    if (i +1) >= len(inventoryab):
        break
    if inventoryab[i] == inventoryab[i+1]:
        inventoryab.remove(inventoryab[i])
print(inventoryab) # [{'hostname': 'sw01'}, {'hostname': 'sw02'}, {'hostname': 'sw03'}]








