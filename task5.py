'''
Task 5: Create Product Info File (User Input)

1. Ask the user for 3 product names & their prices.

2. Write them into a new file products.txt in this format:

3. ProductName | Price

4. Read the file and print each libe with proper formatting.
'''
with open("products.txt", "w") as file:
    for i in range(3):
        print("\nEnter details for product", i + 1)
        product_name = input("Product name: ")
        price = input("Product price: ")
        file.write(product_name + " | " + price + "\n")

print("\nProduct details saved to products.txt")

with open("products.txt", "r") as file:
    lines = file.readlines()

print("\nProduct Information")
print("-------------------")
for line in lines:
    parts = line.strip().split("|")
    product_name = parts[0].strip()
    price = parts[1].strip()
    print("Product:", product_name, "| Price:", price)
