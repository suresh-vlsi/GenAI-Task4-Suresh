'''
Task 4: Generate Summary Report from File

Using only file reading operations:

1. Read all sales values from sales_data.txt.

2. Convert them into integers.

3. Calculate and print:

Total Sales

Highest Sale

Lowest Sale

Average Sale

Do not use any advanced libraries.
'''
with open("sales_data.txt", "r") as file:
    lines = file.readlines()

sales = []
for line in lines:
    sales.append(int(line.strip()))

if len(sales) > 0:
    total_sales = sum(sales)
    highest_sale = max(sales)
    lowest_sale = min(sales)
    average_sale = total_sales / len(sales)

    print("Total Sales:", total_sales)
    print("Highest Sale:", highest_sale)
    print("Lowest Sale:", lowest_sale)
    print("Average Sale:", average_sale)
else:
    print("No sales records found.")
