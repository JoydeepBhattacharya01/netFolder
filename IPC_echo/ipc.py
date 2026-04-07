from multiprocessing import Process, Queue

def sender(q):
    q.put("Hello from Sender")

def receiver(q):
    print("Received:", q.get())

if __name__ == "__main__":
    q = Queue()
    p1 = Process(target=sender, args=(q,))
    p2 = Process(target=receiver, args=(q,))

    p1.start()
    p1.join()
    p2.start()
    p2.join()