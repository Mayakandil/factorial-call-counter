calls=0
def factorial(n):

    global calls 
    calls +=1

    result=1
    for i in range (1,n+1):
        result *= i 
    return result

print("factorial of 5 = ",factorial(5))
print("factorial of 7 = ",factorial(7))
print("factorial of 8 = ",factorial(8))

print("the factorial function has been called ", calls ," times")


