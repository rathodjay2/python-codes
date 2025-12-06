# control_flow.py
# Shows basic control flow: if/else, for-loop, and while-loop.

# if / else example
n = 5  # change this number to see different branches
if n > 0:
    print(f"{n} is positive")
elif n == 0:
    print("n is zero")
else:
    print(f"{n} is negative")

# for-loop example: iterate and print numbers
for i in range(3):
    # print current index
    print(f"for-loop i = {i}")

# while-loop example: countdown
count = 3
while count > 0:
    print(f"countdown: {count}")
    count -= 1
print("Liftoff!")
