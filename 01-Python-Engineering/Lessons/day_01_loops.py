accuracy = [85, 90, 78, 95, 88]
passed = 0

for mark in marks:
    if mark >= 50:
        passed += 1

print("Passed students:", passed)
