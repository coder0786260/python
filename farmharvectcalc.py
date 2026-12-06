field1=120
field2=85
field3=150
field4=95
field5=110

total=field1 + field2 + field3 + field4 + field5
average=total/5

print("Total Harvest      :", total,"kg")
print("Average Harvest    :", average,"kg")

price_per_kg=15
earnings=total*price_per_kg
print("Total Earnings     :", earnings,"$")

bags=total // 25
leftover=total%25
print("Full bags packed   :", bags)
print("Left over grains   :", leftover,"kg")

last_year = 500
print("better than last year :", total>last_year)
print("same as last year     :", total==last_year)
print("at least as good as last year :", total>=last_year)

total +=30
print("Total Harvest after including bonus:", total,"kg") 

total -= 15
print("Total Harvest after seed reserve:", total,"kg")

bags = total // 25
print("Full bags packed after adjustments:", bags)