"""
Task 10. Scope detective
•	(a) Predict the output, then run it:
x = 10
def show():
    x = 5
    print("inside:", x)
show()
print("outside:", x)
•	(b) Write count = 0 and a function inc() that does count += 1. Run it and read the error. Explain why it happens.
•	(c) Fix it in two ways: (1) with the keyword global, and (2) without global, by passing the value in and returning the new value. Which way is better, and why?

"""

count = 0

def inc():
    global count
    count += 1

inc()
inc()
inc()

print("Final Count:", count)