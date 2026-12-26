def calculate_average(values):
    total = sum(values)
    average = total / len(values)
    return average

model_a = [85, 90, 95]
model_b = [70, 80, 90]

print("Model A:", calculate_average(model_a))
print("Model B:", calculate_average(model_b))
