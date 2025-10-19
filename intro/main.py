while True:
    a_str = input("enter range start: ").strip()
    if a_str.lstrip('-').isdigit():
        a = int(a_str)
        break
    else:
        print("error! enter an integer.")

while True:
    b_str = input("enter range end: ").strip()
    if b_str.lstrip('-').isdigit():
        b = int(b_str)
        break
    else:
        print("error! enter an integer.")

while True:
    s = input("enter step (press enter for default 1): ").strip()
    if s == "":
        step = 1
        break
    elif s.lstrip('-').isdigit():
        step = int(s)
        if step > 0:
            break
        else:
            print("step must be a positive number.")
    else:
        print("error! enter a number or press enter.")

if a <= b:
    for i in range(a, b + 1, step):
        print(i, end=" ")
else:
    for i in range(a, b - 1, -step):
        print(i, end=" ")
print()
