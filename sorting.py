students = [
    ("Harsh", 85),
    ("Ankit", 92),
    ("Riya", 85)
]


sorted_students = sorted(students, key= lambda x: (x[-1],x[0]))

print(sorted_students)





marks=[23,45,67,84,-23,-67]
sorted_marks= sorted(marks)
print(sorted_marks)
sorted2_marks = sorted(marks, reverse = True)
print(sorted2_marks)