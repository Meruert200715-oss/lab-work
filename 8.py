def calculate_average(total,count):
    try:
        average = total/count
    except ZeroDivisionError:
        print("You can't divide by zero")
        return None
    else:
        return average
result1 = calculate_average(60,20)
print(result1)
result2 = calculate_average(60,0)
print(result2)