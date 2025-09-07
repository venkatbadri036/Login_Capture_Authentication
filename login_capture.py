import random
import sys
while True:
    n = [random.randint(0,9),
     random.randint(0,9),
     random.randint(0,9),
     random.randint(0,9),
     random.randint(0,9)]
    print(n)
    state = ["enter small number:",
         "enter big number:",
         "enter second small number:",
         "enter second big number:"
         ]
    m = random.choice(state)
    print(m)
    enter = int(input("enter:"))
    n1 = sorted(n)
    if m == "enter small number:":
        if enter == n1[0]:
            print("welcome to main page")
        else:
            print("invlid inputs")

    elif m == "enter big number:":
        if enter == n1[-1]:
            print("welcome to main page")
        else:
            print("invlid inputs")
    elif m == "enter second small number:":
        if enter == n1[1]:
            print("welcome to main page")
        else:
            print("invlid inputs")
    elif m == "enter second big number:":
        if enter == n1[-2]:
            print("welcome to main page")
        else:
            print("invlid inputs")
    else:
        sys.exit()    