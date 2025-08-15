def binary(number):
    l = ""
    while number > 0:
        l = str(number & 1) + l
        number >>= 1
    return l if l else "0"

def rightmost_set_bit(number):
    position = 1
    while number > 0:
        if number & 1:
            print(f"Rightmost set bit is at position {position}")
            return
        position += 1
        number >>= 1
    print("No set bits found (number is 0)")

x = int(input("Enter a number: "))
xbin = binary(x)
print(f"Binary: {xbin}")
rightmost_set_bit(x)