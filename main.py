class Queue(): 
    def __init__(self):
        self.list = [] 
    
    def enqueue(self,item):
        self.list.append(item)
    
    def dequeue(self):
        if len(self.list) < 1:
            return None
        else:
            self.list.pop(0)
       
    def display(self):
        print(self.list)
        print("Number of items in the list : ",len(self.list))

    
q = Queue()
for i in range(1,6):
    q.enqueue(i)

q.display()

q.dequeue()
q.dequeue()

print("list After items have been removed : ")

q.display()


