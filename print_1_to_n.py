def myfun(n):
    if n == 0:          # base condition
        return
    myfun(n - 1)# recursive call
    print(n)            # print after recursive return

n = int(input("Enter n: "))
myfun(n)
