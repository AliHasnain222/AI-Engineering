accuracy = [85, 90, 78, 95, 88]

total = sum(accuracy)
average = total / len(accuracy)
highest = max(accuracy)
lowest = min(accuracy)
difference=highest-lowest;
print("Difference:",difference);
print("Total:", total)
print("Average:", round(average, 2))
print("Highest:", highest)
print("Lowest:", lowest)
