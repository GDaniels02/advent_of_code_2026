
file = open("inputs\\day_2_input.txt","r")
input = list(file.read())

order = {
    "r" : 1,
    "o" : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6
}
current = "r"
distance = 0
input.sort(key=lambda x:x=="r")
input.sort(key=lambda x:x=="v")
input.sort(key=lambda x:x=="b")
input.sort(key=lambda x:x=="g")
input.sort(key=lambda x:x=="y")
input.sort(key=lambda x:x=="o")
print(input)

for item in input:
    current_dist = order[item] - order[current]
    if current_dist <= 0:
        current_dist += 6
    distance += current_dist
    current = item

print(distance)