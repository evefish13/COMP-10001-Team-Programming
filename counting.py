import random
import time

x = random.randint(1,55)  # the number is too big, so I change it to small, then it work.
y = 22
while (y != x):
    print(y)
    y += 1
    time.sleep(0.5)
print("The number was:",y)
