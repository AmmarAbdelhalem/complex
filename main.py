class comp:
    def __init__(self,real,imag):
        self.real = real
        self.imag = imag

    def add(self, other):
        new_real = self.real + other.real
        new_imag = self.imag + other.imag
        return comp(new_real, new_imag)
    
    def sub(self, other):
        new_real = self.real - other.real
        new_imag = self.imag - other.imag
        return comp(new_real, new_imag)
    
    def multi(self, other):
        new_real = (self.real*other.real) + (-(self.imag*other.imag))
        new_imag = (self.real*other.imag) + (self.imag*other.real)
        return comp(new_real, new_imag)
    
    def div(self, other):
        num_real = (self.real*other.real) + (self.imag*other.imag)
        num_imag = (self.real*-other.imag) + (self.imag*other.real)
        dino = (other.real**2) + (other.imag**2)
        new_real = num_real/dino
        new_imag = num_imag/dino
        return comp(new_real, new_imag)

    def conj(self):
        new_image = -self.imag
        return comp(self.real, new_image)     


def parse(string):
    parts = string.split('+')
    real = float(parts[0])
    imag = float(parts[1].replace("i",""))
    return real,imag