#Your Flat Rent.
#Your total amount of food you have ordered
#Total Electricity units you have used in month
#Electricity per unit
#Persons living in room

flat_rent = int(input("Enter your hostel or flat Rent:  "))

food = int(input("Enter your total amount of food you have ordered in the entire month: "))

electricity_units = int(input("Enter total number of electricity units you have used: "))

elec_per_unit = int(input("Enter Electricity's per unit price: "))

persons = int(input("Enter total numbers of person living in room: "))

total_bill = electricity_units * elec_per_unit

final_bill = (flat_rent + food + total_bill) // persons

print(F"Each person will pay {final_bill}")
