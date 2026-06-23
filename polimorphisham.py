class complex:
    def_init_(self):
        self.real = 0
        self.imag = 0
    def_set_value(self,real,imag):
        self.real=real
        self.imag=imag
    def_mul_(self,c):
         temp=complex
         a=self.real
         C=c.real
         b=self.imag
         d=c.imag
         temp.real=(a*C)-(b*d)
         temp.imag=(a*d)+(b*C)
         return temp
     def_display(self):
         print("(",self.real,"+",self.imag,"i)")
c1=complex()
c1.set_value(1,2)
c2=complex()
c2.setvalue(3,4)
c3=c1*c2
c3.display()    
           