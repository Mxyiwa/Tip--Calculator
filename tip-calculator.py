# If the bill was $150.00, the tip percentage was 12%, and the number of people was 5.
# Each person should pay would pay (150 * 0.12) / 5 = $3.60.
# Format the result to 2 decimal places = $3.60

print("Welcome to the Tip Calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
tip_as_percent = tip / 100
total_tip_amount = bill * tip_as_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = "{:.2f}".format(bill_per_person)
print(f"Each person should pay: ${final_amount}")

# Tip Calculator
# This program calculates how much each person should pay when splitting a bill with a tip.
