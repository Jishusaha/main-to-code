#break
for num in range(1, 10):
    if num == 5:
        print(("Breaking at: ", num))
        break
    print(("Current number: ", num))


#continue
for num in range(1, 12):
    if num%2==0:
        continue
    print("Odd number: ", num)


#break & continue
for num in range(1, 10):
    if num==8:
        break
    if num%2==0:
        continue
    print("Processing: ", num)