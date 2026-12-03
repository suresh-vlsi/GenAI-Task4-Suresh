'''
Task 7: Mini Project - Export Discounted Prices

Create a dictionary:

prices = {

"Mouse": 500,

"Keyboard": 800,

"Monitor": 7000,

"Pendrive": 400,

"Camera": 5000

}

Ask the user for a discount percentage.

Write discounted prices into discount_report.txt using:

Product | Original Price | Discounted Price

After writing, read the file and print it to the terminal.

Extra (optional): Write a summary at the bottom of the file:

Total Items: X

Average Discounted Price: Y
'''
prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

discount_percent = float(input("Enter discount percentage: "))
total_discounted_price = 0

with open("discount_report.txt", "w") as file:
    file.write("Product | Original Price | Discounted Price\n")
    file.write("--------------------------------------------\n")

    for product, original_price in prices.items():
        discount_amount = original_price * discount_percent / 100
        discounted_price = original_price - discount_amount

        file.write(product + " | " + str(original_price) + " | "
                   + str(discounted_price) + "\n")
        total_discounted_price = total_discounted_price + discounted_price

    average_discounted_price = total_discounted_price / len(prices)
    file.write("\nTotal Items: " + str(len(prices)) + "\n")
    file.write("Average Discounted Price: "
               + str(average_discounted_price) + "\n")

with open("discount_report.txt", "r") as file:
    report = file.read()

print("\nDiscount Report")
print(report)
