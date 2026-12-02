numbers = {}
with open("input.txt", "r") as f:
    for line in f:
        if line.strip() in numbers:
            numbers[line.strip()] = numbers[line.strip()] + 1
        else:
            numbers.setdefault(line.strip(), 1)

lowestnum = [float('inf'), float('inf'), float('inf')]
lowestkey = ['maxsize', 'maxsize', 'maxsize']
for key in numbers:
    if lowestnum[0] >= lowestnum[1] and lowestnum[0] >= lowestnum[2]:
        greatest = 0
    elif lowestnum[1] >= lowestnum[0] and lowestnum[1] >= lowestnum[2]:
        greatest = 1
    else:
        greatest = 2

    if numbers[key] < lowestnum[greatest]:
        lowestnum[greatest] = numbers[key]
        lowestkey[greatest] = key


print(lowestkey[0], lowestkey[1], lowestkey[2])
print(int(lowestkey[0]) * int(lowestkey[1]) * int(lowestkey[2]))