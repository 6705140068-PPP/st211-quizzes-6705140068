class NumFinder:
    def __init__(self):
        self.smallest = float('inf')#start high 
        self.largest= float('-inf')#start low

    def find(self,nums):
        for n in nums:
            if n < self.smallest:
                self.smallest = n
            elif n> self.largest:
                self.largest = n

nf = NumFinder()
nf.find([4,3,2,1])
print(nf.largest)#expect 25
print(nf.smallest)#expect 4