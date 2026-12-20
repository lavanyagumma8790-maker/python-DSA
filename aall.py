
start = int(input("Enter starting number: "))

num = start

while True:
    if num > 1:
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                break
        else:
            print(num)

    num += 1
