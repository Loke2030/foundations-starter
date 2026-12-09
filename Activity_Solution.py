#Ask users input the regular price of a movie ticket
regular_price = float(input("Enter the regular price of the movie ticket:"))

#Collect information for the three discount rules
age_discount = int(input("Enter your age (years):"))
height_discount = float(input("Enter your height (meters):"))
disability_discount = input("Do you qualify for a disability discount? (y/n):")

#Check the age requirement
if age_discount <= 6:
    ticket_price = 0 * regular_price

#Check the height requirement
elif height_discount <= 1.2:
    ticket_price = 0 * regular_price
    
#Check disability discount eligibility
elif disability_discount.lower() == "y":
    ticket_price = 0.5 * regular_price

else:
    ticket_price = regular_price

#Print the actual price of a movie ticket
print(f"You should pay ${ticket_price:.2f} for the movie ticket.")
