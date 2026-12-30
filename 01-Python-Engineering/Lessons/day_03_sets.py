python_students = {101, 102, 103, 104, 105}
ml_students = {103, 104, 106, 107, 108}

all_students= python_students.union(ml_students)
common_students= python_students.intersection(ml_students)
only_python=python_students.difference(ml_students)
only_ml=ml_students.difference(python_students)
exactly_one=python_students.symmetric_difference(ml_students)
total_unique=len(all_students)
print("All Students:", all_students)
print("Common Students:", common_students)
print("Only Python Students:", only_python)
print("Only ML Students:", only_ml)
print("Students in Exactly One Program:", exactly_one)
print("Total Unique Students:", total_unique)
