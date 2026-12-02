
n = 1001
currentNumber = n ** 2

nums = []
deductions = []
for i in range(currentNumber // 2):
    batch = 4*[2*i+1]
    [deductions.append(num) for num in batch]

j = 0 
nums.append(currentNumber)

while currentNumber > 1:
    currentNumber -= (n-deductions[j])
    nums.append(currentNumber)
    if currentNumber == 1:
        break
    j += 1

print(sum(nums))