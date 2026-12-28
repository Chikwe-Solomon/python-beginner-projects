employees = [
    ["John", 150000, 10000],
    ["Mary", 200000, 15000],
    ["David", 180000, 12000]
]
total_payroll = 0
total_tax = 0 
highest_net_salary = 0 
highest_paid_employee = ""

for employee in employees:
    name = employee[0]
    basic_salary = employee[1]
    allowance = employee[2]
    gross_salary = basic_salary + allowance
    tax = gross_salary * 0.05
    net_salary = gross_salary - tax
    total_payroll += net_salary 
    total_tax += tax
    
    if  net_salary > highest_net_salary:
        highest_net_salary = net_salary
        highest_paid_employee = name
    
average_net_salary = total_payroll / len(employees)

print(total_payroll)
print(total_tax)
print(highest_net_salary)
print(highest_paid_employee)
print(average_net_salary)