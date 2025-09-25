from threading import Thread

def display(n):
    for i in range(n):
        print("Hello World")


t1 = Thread(target = display,args=(4,))
t1.start()

for i in range(5):
        print("Welcome")