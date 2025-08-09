# list Assignment

my_list = []

# Appended list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("my_list:", my_list)
#Result my_list: [10, 20, 30, 40]

# Inserted Dta
my_list.insert(1, 15)
print("my_list:", my_list)
# Result  my_list: [10, 15, 20, 30, 40]

# Extended list
my_list.extend([50, 60, 70])
print("my_list:", my_list)
# Result my_list: [10, 15, 20, 30, 40, 50, 60, 70]

# Popped Item
my_list.pop(7)
print("my_list:", my_list)
#Result my_list: [10, 15, 20, 30, 40, 50, 60]

# Sorted Items
my_list.sort()
print("my_list:", my_list)
# Result [10, 15, 20, 30, 40, 50, 60]

# Indexed Element
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)
# Result Index of 30: 3


