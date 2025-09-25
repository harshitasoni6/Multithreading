from threading import Thread,current_thread
# line no. 3 to 9 executed by t1 thread
def display(n,msg):
    print("t1 thread:",current_thread())
    for i in range(n):
        print(msg)


t1 = Thread(target = display,kwargs={'n':4,'msg':"hello world"})
t1.start()
# line no. 11 12 executed by main thread

print("main thread:",current_thread())
for i in range(5):
        print("Welcome")