'''
Task 2: Read File in Different Ways

Using the same sales_data.txt:

1. Read the entire file using.read() and print it.

2. Read the first line using.readline().

3. Read all lines using .readlines() and convert them into a list of integers. Ensure proper formatting and cleanup of newline characters.
'''
with open("sales_data.txt", "r") as file:
    all_data = file.read()
print("1. Entire file using read():")
print(all_data)

with open("sales_data.txt", "r") as file:
    first_line = file.readline()
print("2. First line using readline():")
print(first_line.strip())

with open("sales_data.txt", "r") as file:
    lines = file.readlines()

sales = []
for line in lines:
    sales.append(int(line.strip()))

print("3. Sales as a list of integers:")
print(sales)
