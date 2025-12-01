# Factorial Call Counter 🔢

This Python script calculates the factorial of different numbers and keeps track of how many times the `factorial()` function has been called.  
The program uses a global counter variable to monitor function calls.

---

## 🔧 Code Used

```python
calls = 0

def factorial(n):
    global calls
    calls += 1

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print("factorial of 5 = ", factorial(5))
print("factorial of 7 = ", factorial(7))
print("factorial of 8 = ", factorial(8))

print("the factorial function has been called ", calls, " times")



#📌 How It Works
- A global variable calls is used to count how many times the function runs.
- Each time factorial(n) is called, calls += 1.
- The factorial is calculated using a simple loop from 1 to n.
- Results are printed along with the total number of calls.



#🧪 Example Output
   factorial of 5 =  120
   factorial of 7 =  5040
   factorial of 8 =  40320
   the factorial function has been called  3  times



# 🚀 How to Run
- Make sure Python 3.x is installed.
- Save the script as:
      factorial_counter.py
- Run:
      python factorial_counter.py



# 📚 Features
- Simple factorial calculation.
- Tracks how many times the function is executed.
- Beginner-friendly implementation.
Uses a loop instead of recursion for clarity.



# 🔮 Possible Improvements
- Add recursive factorial version.
- Compare recursion vs iteration call counts.
- Handle invalid inputs (negative numbers, non-integers).
- Turn this into a class with an internal counter.
