from collections import deque
from abc import ABC,abstractmethod

class data_structure(ABC):
    def __init__(self,lista : list = []):
        self._queue = deque(lista)
    def __repr__(self):
        return self._queue.__repr__()
    @abstractmethod
    def add(self):
        pass
    def pop(self):
        return self._queue.popleft() 
    def is_clear(self):
        return not bool(self._queue)
    def contains(self,element):
        return True if (self._queue.__contains__(element)) else False
    def size(self):
        return len(self._queue)
    def peek(self):
        return self._queue[0] 
    
class queue(data_structure):
    def add(self,element):
        self._queue.append(element)
        return self._queue
    
class stack(data_structure):
    def add(self,element):
        self._queue.appendleft(element)
        return self._queue