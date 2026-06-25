# SALES ANALYZER PROJECT

sales = [5800,5000,7000]

#conditional variable
sale = 2

#loop
while sale >=2:
    sale = int(input("today's sale: "))
    # enter daily sale data
    sales.append(sale)
    print(sales, "was successfully registered")
    break
print("daily sales data successlly registered")

#helper variable
total_sales = sum(sales)
#maximun sales
max_sales = max(sales)

print("total sales for today is :", total_sales)
print("the maximun sales was:", max_sales)




