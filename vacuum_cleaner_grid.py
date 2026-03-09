import random

def display(room):
    for i in room:
        print(i)

room = [
    [1,1,1,1],
    [1,1,1,1],
    [1,1,1,1],
    [1,1,1,1]
]

print("All the rooms are dirty")
display(room)

for i in range(4):
    for j in range(4):
        room[i][j] = random.choice([0,1])

print("Before cleaning the room")
display(room)

z = 0

for i in range(4):
    for j in range(4):
        if room[i][j] == 1:
            print("Vacuum in location:", i, j)
            room[i][j] = 0
            print("Cleaned:", i, j)
            z += 1

performance = (100 - ((z/16) * 100))

print("Room is clean now")
display(room)

print("Performance =", performance, "%")