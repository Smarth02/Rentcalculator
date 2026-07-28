#Inputs we have to take from user
#Total rent
#total food ordered for snacking
#Electricity units spent
#Charge per unit
#Total persons living in that room/flat

#Output
#Total amount you have to pay

Rent=int(input("Enter the rent of the room/flat:"))
Food=int(input("Enter the total amount of food ordered:"))
Electricity_units_spend=int(input("Enter the total of electricity spend:"))
Charge_per_unit=int(input("Enter the charge per unit:"))
persons=int(input("Enter the number of persons living in that room/flat:"))

Total_bill=Electricity_units_spend*Charge_per_unit

Output=(Rent+Food+Total_bill) // persons

print("Total amount you have to pay is:",Output)