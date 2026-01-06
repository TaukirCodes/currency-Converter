#Currency Converter

with open('currencyData.txt') as f:
    lines = f.readlines()

currencyDict = {}
for line in lines:
    parsed = line.split("\t")
    currencyDict[parsed[0]] = [1]

amount = int(input("Enter amount: \n"))
print("Enter the name of currency you want to convert this amount to? Available Options: ")
[print(item) for item in currencyDict.keys()]
currency = input("Please one of these value: \n")
print(f"{amount} INR is equal to {amount * float(currencyDict[currency])}{currency}") 