list = [4, 8, 1, 9, 3]
largest = list[0]
second_largest = list[2]
for i in list:
    if i > largest and largest > second_largest:
        largest = i
        
     

print(second_largest)