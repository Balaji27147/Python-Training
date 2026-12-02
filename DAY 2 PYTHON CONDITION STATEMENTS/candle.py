candle1 = int(input("Enter the number of candle1: "))
candle2 = int(input("Enter the number of candle2: "))
candle3 = int(input("Enter the number of candle3: "))
candle4 = int(input("Enter the number of candle4: "))
candle5 = int(input("Enter the number of candle5: "))
print(candle1, candle2, candle3, candle4, candle5)
if candle1 >= candle2 and candle1 >= candle3 and candle1 >= candle4 and candle1 >= candle5:
    highest = candle1
elif candle2 >= candle1 and candle2 >= candle3 and candle2 >= candle4 and candle2 >= candle5:
    highest = candle2
elif candle3 >= candle1 and candle3 >= candle2 and candle3 >= candle4 and candle3 >= candle5:
    highest = candle3
elif candle4 >= candle1 and candle4 >= candle2 and candle4 >= candle3 and candle4 >= candle5:
    highest = candle4
else:
    highest = candle5
count = 0
if candle1 == highest:
    count += 1
if candle2 == highest:
    count += 1
if candle3 == highest:
    count += 1
if candle4 == highest:
    count += 1
if candle5 == highest:
    count += 1
print("Highest candle:", highest)
print("Number of tallest candles:", count)
