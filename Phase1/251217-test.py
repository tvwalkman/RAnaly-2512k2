file_handle = open("./test_mvp_phase1.py", 'w') 
file_handle.write("# The first line\n")
file_handle.close() 

# • a new character to indicate when a line ends

class A:
    def __init__(self,i=0):
        self.i = i
    def m1(self):
        self.i += 1

class B(A):
    def __init__(self,j=0):
        super().__init__()
        self.j = j
    def m1(self):
        super().m1()  # 调用父类的m1方法

b = B()
b.m1()
print(b.i)
print(b.j)