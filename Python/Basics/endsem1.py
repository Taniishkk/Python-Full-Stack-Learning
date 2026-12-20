import numpy as np 

names = np.array(["Sita", "Rekha", "Raj", "Abhay", "John", "Amit"])
marks = np.array([45, 65, 75, 35, 85, 40])  
classes = np.array(["A", "B", "C", "D", "E", "E"])



index = np.argmax(marks)

print("topper:",names[index])
print("marks:",marks[index])