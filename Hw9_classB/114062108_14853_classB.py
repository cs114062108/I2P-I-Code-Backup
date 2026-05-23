class QueueTypeError(TypeError):
    pass

class QueueIndexError(IndexError):
    pass

class WindowedQueueIterator:
    def __init__(self, windowed_list):
        self.windowed_list = windowed_list
        self.index = 0
        # By me
        self.lenth = len(self.windowed_list)
        self.window_size = self.windowed_list.window_size
 
    def __next__(self):
        # TODO:
        # Return next window and increase self.index
        if self.windowed_list:
            if self.index <= self.lenth - 1:
                served_window = self.windowed_list[self.index]
                if self.index < self.lenth - 1:
                    self.index += 1
                return served_window
            else:
                raise StopIteration
        return None
        #raise NotImplementedError
 
 
class WindowedQueue:
    def __init__(self, window_size=2):
        self.data = list()
        self.window_size = window_size
        self.set_window_size(window_size)  
 
    def set_window_size(self, window_size):
        # TODO:
        # set self.window_size to window size
        self.window_size = window_size
        #raise NotImplementedError
 
    def __len__(self):
        # TODO:
        # return the number of windows
        lenth = len(self.data)
        windows = lenth // self.window_size
        if lenth % self.window_size != 0:
            windows += 1
        return windows
        #raise NotImplementedError
 
    def __iter__(self):
        return WindowedQueueIterator(self)
    
    # By me: try slicing
    def __getitem__(self, i):
        if isinstance(i, int):
            lenth = len(self.data)
            index = self.window_size*i
            if index > lenth-1:
                raise QueueIndexError("WindowQueue index out of range")
            remain = lenth - index
            if remain > self.window_size:
                return self.data[index:index+self.window_size]
            else:
                return self.data[index:index+remain]
        else:
            raise QueueTypeError(type(i).__name__ + "not supported.")
 
    def insert(self, ID: int):
        # TODO:
        # insert ID to the end of queue
        self.data.append(ID)
        #raise NotImplementedError
 
    def serve(self):
        # TODO:
        # serve the customers in the first window, and remove these customers from the queue
        # if the queue is empty, return None
        # otherwise, return a list that contains the served customers 
        # (the order of customers should be same as the queue)
        if self.data:
            lenth = len(self.data)
            if lenth > self.window_size:
                served_window = self.data[:self.window_size]
                for _ in range(self.window_size):
                    self.data.pop(0)
            else:
                served_window = self.data[:]
                self.data.clear()
            return served_window
        return None
        #raise NotImplementedError
    
    # By me
    def __bool__(self) -> bool:
        return bool(self.data)
 
# DO NOT modify the code below

num_ops = int(input())
wl = WindowedQueue()
 
for i in range(num_ops):
    op = input().split()
 
    if op[0] == "INSERT":
        ID = int(op[1])
        wl.insert(ID)
    elif op[0] == "SERVE":
        served = wl.serve()
        if served != None:
            print(f"Serve customers: {served}")
        else:
            print("No customer to be served")
    elif op[0] == "LEN":
        print(len(wl))
    elif op[0] == "SET_WIN_SIZE":
        S = int(op[1])
        wl.set_window_size(S)
    elif op[0] == "SHOW_QUEUE":
        k = int(op[1])
        it = iter(wl)
        for _ in range(k):
            if _ == k - 1:
                print(next(it))
            else:
                print(next(it), end=',')