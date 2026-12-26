# Number Formating 

number_example_1 = 123456.891234

print(f"{number_example_1:.2f}")
print(f"{number_example_1:,}")
print(f"{number_example_1:.2e}")


print()
# computer architecture printing format 

number_example_2 = 255

print(f"Decimal: {number_example_2:.2f}")
print(f"Binary: {number_example_2:b}")
print(f"Hexadecimal: {number_example_2:x}")
print(f"Octal: {number_example_2}")


print()

# Model training log format printing 

epoch = 5
total_epoch = 100
accuracy = 0.97852
loss = 0.00234567
learning_rate = 0.0001

print(f"Epoch = [{epoch:03d}/100]")
print(f"Accuracy: {accuracy:.2%}")
print(f"Loss: {loss:.6f}")
print(f"Learning rate: {learning_rate:.2e}")


print()

# Hardware specifications format printing 

hardware = [
    ("CPU", 10, "cores"),
    ("GPU", 10, "cores"),
    ("RAM", 16, "GB"),
    ("SSD", 256, "GB")
]

print(f"{'COMPONENT':<12} {'VALUE':^10} {'UNIT':>12}")
print("-" * 36)
for component, value, unit in hardware:
    print(f"{component:<12} {value:^10} {unit:>12}")

print("-" * 36)
print(f"Total components: {len(hardware)}")





