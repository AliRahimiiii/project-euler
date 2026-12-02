
nums = []
for i in range(100, 1000000):
    digits = list(str(i))
    calc = sum([int(digit) ** 5 for digit in digits])
    if calc == i:
        nums.append(i)


print(sum(nums))