class Nodo:
    def __init__(self, dato=0, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente
        # print(f'Nodo construido con {self.dato}')

    def __del__(self):
            # print(f'Nodo destruido con {self.dato}')
            pass

    def __str__(self):
        estado = f'| {self.dato} |'
        if self.siguiente != None:
            estado += ' -> '
        return estado

class Cola:
    def __init__(self):
        self.primero = None
        self.ultimo = None

    def __del__(self):
         self.liberaMemoria()

    def push(self, dato):
         if self.estaVacia():
              self.primero = Nodo(dato, None)
              self.ultimo = self.primero
         else:
              self.ultimo.siguiente = Nodo(dato, None)
              self.ultimo = self.ultimo.siguiente

    def pop(self):
        d = None
        if not self.estaVacia():
            d = self.primero.dato
            if self.primero==self.ultimo:
                del self.primero
                self.primero = None
                self.ultimo = None
            else:
                aux = self.primero
                self.primero = self.primero.siguiente
                del aux
        return d

    def estaVacia(self):
        return self.primero==None and self.ultimo==None
    
    def liberaMemoria(self):
         while not self.estaVacia():
              print(f'Se elimina {self.pop()}')
