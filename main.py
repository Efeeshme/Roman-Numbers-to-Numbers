

def roman_s_to_c(s):

    sum = 0
    preValue = 0

    value = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}


    for c in s:
        currentValue = value[c]
        sum += ( currentValue - preValue * 2  if currentValue > preValue else
                currentValue)

        preValue = currentValue

    return sum


user_input = input("Enter Roman Number: ")
result = roman_s_to_c(user_input)
print(result)










