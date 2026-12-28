daily_sales = [15000, 22000, 18000, 9000, 30000, 12000, 25000, 8000, 35000, 20000]

total_sales = 0
average_sales = 0
high_sales_days = 0
low_sales_days = 0
highest_sales = daily_sales[0]
lowest_sales = daily_sales[0]

for sales in daily_sales:
    print(sales)
    total_sales += sales
    
    if sales > 20000:
       high_sales_days += 1

    if sales < 15000:
       low_sales_days += 1 

    if sales > highest_sales:
       highest_sales = sales

    if sales < lowest_sales:
      lowest_sales = sales 

average_sales = total_sales / len(daily_sales)

print(total_sales)
print(average_sales)
print(high_sales_days)
print(low_sales_days)
print(highest_sales)
print(lowest_sales)