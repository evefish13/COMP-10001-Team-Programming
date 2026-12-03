import random
import time

x = random.randint(1,5556)
y = 0
while (y != x):
    print(y)
    y += 1
    time.sleep(0.5)
print("The number was:",y)
