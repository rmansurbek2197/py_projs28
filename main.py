import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def thread1():
    with lock1:
        print("Thread 1: Lock 1 ga ega")
        time.sleep(1)
        with lock2:
            print("Thread 1: Lock 2 ga ega")

def thread2():
    with lock2:
        print("Thread 2: Lock 2 ga ega")
        time.sleep(1)
        with lock1:
            print("Thread 2: Lock 1 ga ega")

t1 = threading.Thread(target=thread1)
t2 = threading.Thread(target=thread2)

t1.start()
t2.start()

t1.join()
t2.join()

def thread1_yechim():
    with lock1:
        print("Thread 1 (yechim): Lock 1 ga ega")
        time.sleep(1)
    with lock2:
        print("Thread 1 (yechim): Lock 2 ga ega")

def thread2_yechim():
    with lock1:
        print("Thread 2 (yechim): Lock 1 ga ega")
        time.sleep(1)
    with lock2:
        print("Thread 2 (yechim): Lock 2 ga ega")

t1_y = threading.Thread(target=thread1_yechim)
t2_y = threading.Thread(target=thread2_yechim)

t1_y.start()
t2_y.start()

t1_y.join()
t2_y.join()