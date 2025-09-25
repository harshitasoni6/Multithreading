
from threading import Thread,current_thread
import os
def display():
    for i in range(4):
        print("hello world")

def show():
    for i in range(4):
        print("welcome")

t1 = Thread(target = display)
t1.start()
t1.setName("myThread1")#warning
print(t1.ident)
print(t1.native_id)
print(os.getpid())
print(t1.name)

#print(t1.getName())#warning

t2 = Thread(target = show)
t2.name  = "myThread2"
t2.start()

print(t2.name)

#print(t2.getName())#warning

current_thread().name = "MyMainThread"
print(current_thread().name)