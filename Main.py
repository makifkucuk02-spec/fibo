def fib (x):
    print(1)
    print(1)
    first = 1
    second = 1
    while (x > 0):
        temp = first
        first = second
        second = temp + second
        print (second)
        x -= 1
fib (int(input("kaç tane fibonacci yazdıralım sana: ")))
