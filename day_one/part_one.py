numbers = {}
with open("input.txt", "r") as f:
    for line in f:
        if line in numbers:
            numbers[line] = numbers[line] + 1
        else:
            numbers.setdefault(line, 1)

highestnum = [-1, -1, -1]
highestkey = ['-1', '-1', '-1']
for key in numbers:
    if numbers[key] > highestnum[0]:
        highestnum[0] = numbers[key]
        highestkey[0] = key
    elif numbers[key] > highestnum[1]:
        highestnum[1] = numbers[key]
        highestkey[1] = key
    elif numbers[key] > highestnum[2]:
        highestnum[2] = numbers[key]
        highestkey[2] = key


print(highestkey[0], highestkey[1], highestkey[2])
print(int(highestkey[0]) * int(highestkey[1]) * int(highestkey[2]))