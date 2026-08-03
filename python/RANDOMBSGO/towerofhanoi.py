def hanoitower(n, source, target, auxi):
    if n == 0:
        return
    hanoitower(n - 1, source, auxi, target)
    print("Move disk", n,  "from ", source, "to ", "target")
    hanoitower(n - 1, auxi, target, source)

n = int(input("Enter the number of disks in hanoi tower: "))

hanoitower(n, 'A', 'C', 'B')