name = input("Employee Name: ")
hourly_wage = float(input("Hourly Wage: "))
overtime_hours = int(input("Overtime Hours: "))

overtime_amount = overtime_hours * hourly_wage * 1.5

print("Overtime Amount:", overtime_amount)
