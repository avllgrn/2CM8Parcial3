from Clases.ClaseCola import Cola
from Clases.ClaseCola import Nodo

class IteradorLSE:
    def __init__(self, L):
        self.aux = L.primero

    def __iter__(self):
        return self

    def __next__(self):
        if self.aux != None:
            n = self.aux
            self.aux = self.aux.siguiente
            return n
        else:
            raise StopIteration

class LSE (Cola):
    def __iter__(self):
        return IteradorLSE(self)

    def __str__(self):
        cadena = ''
        for n in self:
            cadena += str(n)
        return cadena

    def muestraLista(self):
        print( self )

    def insertaUltimo(self, dato):
        self.push(dato)

    def eliminaPrimero(self):
        dato = None
        if not self.estaVacia():
            dato = self.pop()
        return dato

    def insertaPrimero(self, dato):
        if self.estaVacia():
            self.primero = Nodo(dato, None)
            self.ultimo = self.primero
        else:
            self.primero = Nodo(dato, self.primero)

    def eliminaUltimo(self):
        dato = None
        if not self.estaVacia():
            dato = self.ultimo.dato
            if self.primero==self.ultimo:
                del self.primero
                self.primero = None
                self.ultimo = None
            else:
                aux = self.primero
                while aux.siguiente!=self.ultimo:
                    aux = aux.siguiente
                del self.ultimo
                aux.siguiente = None
                self.ultimo = aux
        return dato

    def cuentaNodos(self):
        n = 0
        aux = self.primero
        while aux != None:
            n += 1
            aux = aux.siguiente
        return n

    def __len__(self):
        return self.cuentaNodos()

    def busca(self, dato):
        encontrado = False
        aux = self.primero
        while aux != None:
            if dato == aux.dato:
                encontrado = True
                break
            aux = aux.siguiente

        return encontrado

    def __contains__(self, dato):
        return self.busca(dato)

    def elimina(self, dato):
        eliminado = False

        if not self.estaVacia():
            if dato == self.primero.dato:
                self.eliminaPrimero()
                eliminado = True
            elif dato == self.ultimo.dato:
                self.eliminaUltimo()
                eliminado = True
            else:
                aux1 = self.primero
                aux2 = self.primero.siguiente
                while aux2 != None:
                    if dato == aux2.dato:
                        break
                    aux1 = aux1.siguiente
                    aux2 = aux2.siguiente

                if aux2 != None:
                    aux1.siguiente = aux2.siguiente
                    del aux2
                    eliminado = True

        return eliminado

    def inserta(self, dato):
        if self.estaVacia() or dato <= self.primero.dato:
            self.insertaPrimero(dato)
        elif dato >= self.ultimo.dato:
            self.insertaUltimo(dato)
        else:
            aux1 = self.primero
            aux2 = self.primero.siguiente
            while dato > aux2.dato:
                aux1 = aux1.siguiente
                aux2 = aux2.siguiente
            aux1.siguiente = Nodo(dato, aux2)
