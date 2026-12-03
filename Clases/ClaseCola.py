from subprocess import run

class Nodo:
    def __init__(self, dato=0, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente

    def __str__(self):
        cadena = f'| {self.dato} |'
        if self.siguiente!=None:
            cadena += ' -> '
        return cadena

class Cola:
    def __init__(self):
        self.primero = None
        self.ultimo = None

    def __del__(self):
        self.liberaCola()

    def push(self, dato):
        if self.estaVacia():
            self.primero = Nodo(dato, None)
            self.ultimo = self.primero
        else:
            self.ultimo.siguiente = Nodo(dato, None)
            self.ultimo = self.ultimo.siguiente

    def pop(self):
        dato = self.primero.dato
        if self.primero == self.ultimo and self.primero!=None:
            del self.primero
            self.primero = None
            self.ultimo = None
        else:
            aux = self.primero
            self.primero = self.primero.siguiente
            del aux
        return dato

    def estaVacia(self):
        return self.primero==None and self.ultimo==None 

    def liberaCola(self):
        while not self.estaVacia():
            print(self.pop())

if __name__ == '__main__':
    run('cls', shell=True)

    C = Cola()

    C.push(5)
    C.push(3)
    C.push(7)
    C.push(-4)

    # print( C.pop() )
    # print( C.pop() )

    C.push(9)

    # print( C.pop() )
    # print( C.pop() )
    # print( C.pop() )

    # print( C.pop() )   #Jamás debe hacerse

    print('\n\nFin del programa\n\n\n')