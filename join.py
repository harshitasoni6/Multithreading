from time import sleep 
from threading import Thread
video = ['OOP Syllabus','constructor','deconstructor','file handling']

def vdoUpload():
    for vid in video:
        print(f"{vid} started uploading...")
        sleep(1)
        print(f"{vid} uploaded...")
def vdoSubscribe():
    for vid in video:
        print(f"{vid} is uploaded. Please subscribe...")
t1 = Thread(target = vdoUpload)
t1.start()
t1.join()
t2 = Thread(target = vdoSubscribe)
t2.start()
t2.join()
for i in range(4):
    sleep(0.5)
    print("Checking copyrights")



