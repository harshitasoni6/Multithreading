from threading import Thread,current_thread
# line no. 3 to 9 executed by t1 thread
class Example:
     def display(self):
        print("t1 thread:",current_thread())
        for i in range(4):
            print("hello world!")

e1 = Example()
t1 = Thread(target = e1.display)
t1.start()
# line no. 11 12 executed by main thread

print("main thread:",current_thread())
for i in range(5):
        print("Welcome")