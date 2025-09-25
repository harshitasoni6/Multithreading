from threading import Thread,current_thread
# line no. 3 to 9 executed by t1 thread
class Example:
     @staticmethod  #we cannot use self in staticmethod
     def display(n,msg):
        print("t1 thread:",current_thread())
        for i in range(n):
            print(msg)

e1 = Example()
#we give class refrence for static method 
t1 = Thread(target = Example.display,args=(4,"hello world"))
t1.start()
# line no. 11 12 executed by main thread

print("main thread:",current_thread())
for i in range(5):
        print("Welcome")