from collections import Counter
import math

with open("part-1-input.txt") as file:
    lines = file.read().splitlines()

items = [int(i) for i in lines]
counter = Counter(items)

most_common = counter.most_common(3)
most_common_values = [item[0] for item in most_common]
most_common_product = math.prod(most_common_values)

least_common_values = [item[0] for item in counter.most_common()[:-3-1:-1]]
least_common_product = math.prod(least_common_values)

print(f"Most Common Values: {most_common_values}")
print(f"Most Common Product: {most_common_product}")

print(f"\nLeast Common Values: {least_common_values}")
print(f"Least Common Product: {least_common_product}")
