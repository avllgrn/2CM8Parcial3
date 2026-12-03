from subprocess import run

class Nodo:
    def __init__(self, dato=0, inferior=None):
        self.dato = dato
        self.inferior = inferior

    def __str__(self):
        cadena = f'| {self.dato} |'
        if self.inferior!=None:
            cadena += ' -> '
        return cadena

class Pila:
    def __init__(self):
        self.tope = None

    def __del__(self):
        self.liberaPila()

    def push(self, dato):
        self.tope = Nodo(dato, self.tope)

    def pop(self):
        dato = self.tope.dato
        aux = self.tope
        self.tope = self.tope.inferior
        del aux
        return dato

    def estaVacia(self):
        return self.tope==None

    def liberaPila(self):
        while not self.estaVacia():
            print(self.pop())

if __name__ == '__main__':
    run('cls', shell=True)

    P = Pila()

    P.push(5)
    P.push(3)
    P.push(7)
    P.push(-4)

    # print( P.pop() )
    # print( P.pop() )

    P.push(9)

    # print( P.pop() )
    # print( P.pop() )
    # print( P.pop() )

    # print( P.pop() )   #Jamás debe hacerse

    print('\n\nFin del programa\n\n\n')