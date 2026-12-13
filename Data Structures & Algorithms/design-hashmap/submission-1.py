class MyHashMap:
    def __init__(self):
        self.data = []
        
    def put(self, key: int, value: int) -> None:
        if not self.data:
            self.data.append([key,value])

        for j in self.data:
            print("j : ",j)
            print("value of key : ",j[0])
            if j[0] == key:
                j[1] = value
                return

        self.data.append([key, value]) 

    def get(self, key: int) -> int:
        print("inside get")
        for j in self.data:
            if j[0] == key:
                return j[1]
        
        return -1
        
    def remove(self, key: int) -> None:
        print("inside remove")
        for j in self.data:
            if j[0] == key:
                self.data.remove(j)
                # break

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)