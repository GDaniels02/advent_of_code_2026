import time

intime = time.perf_counter()
file = open("inputs\\day_3_input.txt","r") # puzzle input file
# file = open("test.txt","r") # testing file
input = file.read().split()

square_count = 0
for i in range(len(input)-1):
    line = list(input[i])
    for j in range(len(line)-1):
        current = line[j]
        if current == ".":
            continue
        for i2 in range(i,len(input)):
            for j2 in range(j+1,len(line)):
                if (input[i2][j2] == "#") & (j-(i2-i) >= 0) & (i2+j2-j < len(input)):
                    if (input[i+(j2-j)][j-(i2-i)] == "#") & (input[i2+(j2-j)][j2 - (i2-i)] == "#"):
                        square_count += 1

print(square_count)

print(f"runtime: {time.perf_counter() - intime:.4f} s")











# Part 1 code:
#
# square_count = 0
# for i in range(len(input)-1):
#     line = list(input[i])
#     for j in range(len(line)-1):
#         current = line[j]
#         if current == ".":
#             continue
#         for k in range(j+1,len(line)):
# #            print(f"Tree at ({i},{j})")
#             if (line[k] == "#") & (i+k-j < len(input)):
# #                print(f"i: {i}, j: {j}, k: {k}")
#                 if (input[i+(k-j)][j] == "#") & (input[i+(k-j)][k] == "#"):
# #                    print("square")
#                     square_count +=1

# print(square_count)