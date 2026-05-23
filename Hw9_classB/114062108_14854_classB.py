from abc import ABC, abstractmethod

class BasicPQ(ABC):
    def __init__(self):
        self.data = list()
        self.lenth = len(self.data)
    
    def insert(self, val):
        # TODO
        # insert an element with value val into the priority queue
        self.data.append(val)
        self.lenth = len(self.data)
        #raise NotImplementedError

    @abstractmethod
    def delete(self):
        #raise NotImplementedError
        pass

    def __iter__(self):
        self.index = 0
        return self
    def __next__(self):
        # TODO
        # if there is a next (in the insertion order) value in self.data, return it and increase self.index 
        # otherwise, raise StopIteration
        if self.index <= self.lenth-1:
            value = self.data[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration
        #raise NotImplementedError

    # By me
    def __len__(self) -> int: # len()
        return len(self.data)
    
    def __contains__(self, i) -> bool: # i in self
        return i in self.data

class MinPQ(BasicPQ):
    def delete(self):
        # TODO
        # delete the minimum value in the priority queue
        self.data.remove(min(self.data))
        self.lenth = len(self.data)
        #raise NotImplementedError

class MaxPQ(BasicPQ):
    def delete(self):
        # TODO
        # delete the maximum value in the priority queue
        self.data.remove(max(self.data))
        self.lenth = len(self.data)
        #raise NotImplementedError
        
def Inter(max_pq: MaxPQ, min_pq: MinPQ):
    # TODO
    # return the number of elements that are in both min-priority-queue and max-priority-queue
    count = 0
    if len(max_pq) <= len(min_pq):
        max_pq_it = iter(max_pq)
        for i in max_pq_it:
            if i in min_pq:
                count += 1
    else:
        min_pq_it = iter(min_pq)
        for i in min_pq_it:
            if i in max_pq:
                count += 1
    return count
    #raise NotImplementedError
    

# DO NOT change the code below

num_ops = int(input())
min_pq = MinPQ()
max_pq = MaxPQ()

for i in range(num_ops):
    op = input().split()
    if op[0] == "INSERT":
        val = int(op[1])
        min_pq.insert(val)
        max_pq.insert(val)
    elif op[0] == "DELETE":
        if op[1] == "M":
            max_pq.delete()
        else:
            min_pq.delete()
    elif op[0] == "ITER":
        if op[1] == "M":
            it = iter(max_pq)    
            print("Elements in the max-priority-queue:", end=' ')
            for i in it:
                print(i, end=' ')
            print()
        else:
            it = iter(min_pq)    
            print("Elements in the min-priority-queue:", end=' ')
            for i in it:
                print(i, end=' ')
            print()
    elif op[0] == "INTER":
        print(Inter(max_pq, min_pq))