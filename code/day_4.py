import time

intime = time.perf_counter()
file = open("inputs\\day_4_input.txt","r") # puzzle input file
# file = open("inputs\\barcode_input","r") # puzzle input file
# file = open("test.txt","r") # testing file
input = file.read()
# input = input.split()
input = input.replace("\n","")
input = [input]

COLORS = ["r","o","y","g","b","v"]
instr_total = 0

for barcode in input:
    barcode = list(barcode)
#    print(f"barcode: {barcode}")
    is_color = []
    for i in range(len(barcode)):
        if set(barcode[i]).intersection(COLORS) != set():
            is_color.append(i)
    if is_color == []:
        instr_total += 1
#        print(f"no colors found in {barcode}, instruction length is 1")
        continue
#    print(f"is_color: {is_color}")
    for i in range(1, len(barcode) + 1):
#        print(f"i: {i}")
        passed = True
        # i = possible length of instructions
        remainder = [x % i for x in is_color]
#        print(f"remainder: {remainder}")
        for j in range(0,i):
#            print(f"j: {j}")
            # j = each possible remainder for instructions of i length
            indices = [k for k,x in enumerate(remainder) if x == j]
#            print(f"indices: {indices}")
            match = []
            for k in range(len(indices)):
                # k = number of colors that match remainder j
                match.append(barcode[is_color[indices[k]]])
#            print(f"match: {set(match)}")
            if len(set(match)) > 1:
                
                passed = False
                break
        if passed:
            instr_total += i
#            print(f"barcode {barcode} has instruction length {i}")
            break

print(instr_total)
print(f"Runtime: {time.perf_counter()-intime:.4f} s")