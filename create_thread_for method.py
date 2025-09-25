from time import sleep 
from threading import Thread
video = ['OOP Syllabus','constructor','deconstructor','file handling']

class MyClass(Thread):
    def __init__(self,val) :
        print("constructor called")
        self.kid = val 
        # if we don't call the init of Thread class then it will show error because there are some important variable are initialised it will not inherited and through error 
        Thread.__init__(self)
    def compression(self):
        print("Video compression code")

    def run(self):
        self.compression()
        if self.kid:
            print("Suitable for kids")
        for vid in video:
            print(f"{vid} started uploading...")
            sleep(1)
            print(f"{vid} uploaded...")

t1 = MyClass(True)
t1.start()

for i in range(4):
    sleep(0.5)
    print("Checking copyrights")



