from common import helpers as ch
from itertools import product
import math
from functools import cache
from collections import defaultdict

file_path = ch.input_path(__file__)

with open(file_path, "r") as file:
    barcodes = file.read().splitlines()

def equivalence(*, candidate, barcode): 

    for i in range(len(barcode)):
        if barcode[i] == "?": 
            continue

        if candidate[i] != barcode[i]: 
            return False

    return True


def first() :
    total = 0
    for barcode in barcodes:
        elements = set([i for i in barcode if i != "?"])
        if not elements:
            total += 1
            continue

        for i in range(1, len(barcode) + 1):
            if i == len(barcode):
                total += len(barcode)
                break

            mul = math.ceil(len(barcode) / i)
            for per in product(elements, repeat = i):

                result = (''.join(per) * mul)

                if equivalence(candidate=result, barcode=barcode):
                    total += len(per)
                    #print(f"Found smallest sequence: {''.join(per)} with size for {barcode}")
                    break
            else: 
                continue
            break
    print(f"Result to part1 is {total}")

def second():
    barcode = ''.join(barcodes)

    cut = len(barcode) - 1
    # belongs to the right side
    total = len(barcode)

    while cut > 0: 
        i = 0
        constraints = {}
        while cut + i < len(barcode) and (barcode[i] == barcode[cut+i] or barcode[cut+i]== "?" or barcode[i] == "?"):
            if barcode[i] == "?" and barcode[cut + i] != "?":
                if i % cut in constraints and constraints[i % cut ] != barcode[cut + i]:
                    break
                else:
                    constraints[i % cut] = barcode[cut + i]

            i += 1 

        if cut + i == len(barcode):
            total = cut

        cut -= 1

    print(f"Result to part2 is {total}")
            

if __name__ == "__main__": 
    first() 
    second()