from threading import Thread,main_thread,active_count,enumerate,get_native_id

def display():
    print("native id of thread1 : ",get_native_id())
    print("main thread details: ",main_thread())
    for i in range(4):
        print("hello world")

def show():
    for i in range(4):
        print("welcome")

t1 = Thread(target = display)
print("before",t1.is_alive())
t1.start()
print("native id of main thread: ",get_native_id())

print("no of thread: " ,active_count())
print("no of thread details: " ,enumerate())
print("after",t1.is_alive())



