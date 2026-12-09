import random
import math

n = 10

x = []
y = []

for i in range(n):
    x.append(random.randint(0, 22))
    y.append(random.randint(0, 22))

print("Node Coordinates:")
for i in range(n):
    print(i+1, x[i], y[i])

r = int(input("Enter range: "))

print("Neighbour Table:")

for i in range(n):
    print("Node", i+1, ":")

    for j in range(n):
        if i != j:
            d = math.sqrt((x[j]-x[i])**2 + (y[j]-y[i])**2)

            if d < r:
                print("Neighbour:", j+1, "Distance:", round(d, 2))