rows = int(input("Enter the total number of rows: "))
num = 1

print("floyd's triangle")

for i in range(1, rows + 1):
    for i in range(1, i+1):
        print(num, end='  ')
        num =  num + 1
    print()