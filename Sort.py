import numpy as np
data_type = [("Name","S15"),("Class",int),("height",float)]
student_details = [("Abdul",8,5.0),("Wassay",7,4.8),("Anas",3,4.0),("Hanan",8,4.9),("Ayyan",6,5.1)]
students = np.array(student_details,dtype = data_type)
print("Original Array")
print(students)
print("Sorting By Height")
print(np.sort(students,order = "height"))
print("Sorting By Class")
print(np.sort(students,order = "Class"))
arr = [(1000,23,45,6,7,89,99)]
print(np.sort(arr))
data_type2 = [("Maths","S4"),("Science",int)]
arr2 = [("100",90),("98",89),("87",65),("94",4),("76",54)]
marks = np.array(arr2,dtype = data_type2)
print(marks)
print(np.sort(marks,order = "Maths"))