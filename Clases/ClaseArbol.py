from Clases.Cola import Cola

class Nodo:
    def __init__(self, izquierdo=None, dato=None, derecho=None):
        self.izquierdo = izquierdo
        self.dato = dato
        self.derecho = derecho

    def __str__(self):
        return f'| {self.dato} |'

class Arbol:
    def __init__(self):
        self.raiz = None

    def __del__(self):
        self.liberaMemoria()

    def estaVacio(self):
        return self.raiz==None

    def inserta(self, dato):
        if self.estaVacio():
            self.raiz = Nodo(None, dato, None)
        else:
            self.insertaR(self.raiz, dato)

    def insertaR(self, aqui, dato):
        if aqui!=None:
            if dato<=aqui.dato and aqui.izquierdo==None:
                aqui.izquierdo = Nodo(None, dato, None)
            elif dato>aqui.dato and aqui.derecho==None:
                aqui.derecho = Nodo(None, dato, None)
            elif dato<=aqui.dato and aqui.izquierdo!=None:
                self.insertaR(aqui.izquierdo, dato)
            elif dato>aqui.dato and aqui.derecho!=None:
                self.insertaR(aqui.derecho, dato)

    def muestraPreOrdem(self):
        if not self.estaVacio():
            self.muestraPreOrdemR(self.raiz)

    def muestraPreOrdemR(self, aqui):
        if aqui!=None:
            print(aqui, end='')
            self.muestraPreOrdemR(aqui.izquierdo)
            self.muestraPreOrdemR(aqui.derecho)

    def muestraInOrdem(self):
        if not self.estaVacio():
            self.muestraInOrdemR(self.raiz)

    def muestraInOrdemR(self, aqui):
        if aqui!=None:
            self.muestraInOrdemR(aqui.izquierdo)
            print(aqui, end='')
            self.muestraInOrdemR(aqui.derecho)

    def muestraPostOrdem(self):
        if not self.estaVacio():
            self.muestraPostOrdemR(self.raiz)

    def muestraPostOrdemR(self, aqui):
        if aqui!=None:
            self.muestraPostOrdemR(aqui.izquierdo)
            self.muestraPostOrdemR(aqui.derecho)
            print(aqui, end='')

    def busca(self, dato):
        return self.buscaR(self.raiz, dato)

    def buscaR(self, aqui, dato):
        if aqui==None:
            return False
        elif aqui.dato == dato:
            return True
        elif dato < aqui.dato:
            return self.buscaR(aqui.izquierdo, dato)
        elif dato > aqui.dato:
            return self.buscaR(aqui.derecho, dato)

    def profundidad(self, dato):
        if self.estaVacio():
            return None
        else:
            return self.profundidadR(self.raiz, dato, 0)

    def profundidadR(self, aqui, dato, nivel):
        if aqui==None:
            return None
        elif dato == aqui.dato:
            return nivel
        elif dato < aqui.dato:
            return self.profundidadR(aqui.izquierdo, dato, nivel+1)
        elif dato > aqui.dato:
            return self.profundidadR(aqui.derecho, dato, nivel+1)

    def menor(self):
        return self.menorR(self.raiz)

    def menorR(self, aqui):
        if aqui==None:
            return None
        elif aqui.izquierdo==None:
            return aqui.dato
        else:
            return self.menorR(aqui.izquierdo)

    def mayor(self):
        return self.mayorR(self.raiz)

    def mayorR(self, aqui):
        if aqui==None:
            return None
        elif aqui.derecho==None:
            return aqui.dato
        else:
            return self.mayorR(aqui.derecho)

    def cuenta(self):
        return self.cuentaR(self.raiz)

    def cuentaR(self, aqui):
        if aqui==None:
            return 0
        return 1 + self.cuentaR(aqui.izquierdo) + self.cuentaR(aqui.derecho)

    def acumula(self):
        return self.acumulaR(self.raiz)

    def acumulaR(self, aqui):
        if aqui==None:
            return 0
        return aqui.dato + self.acumulaR(aqui.izquierdo) + self.acumulaR(aqui.derecho)

    def altura(self):
        if self.estaVacio():
            return None
        else:
            return self.alturaR(self.raiz, 0)

    def alturaR(self, aqui, nivel):
        if aqui==None:
            return nivel-1

        alturaI = self.alturaR(aqui.izquierdo, nivel+1)
        alturaD = self.alturaR(aqui.derecho, nivel+1)
        if alturaI > alturaD:
            return alturaI
        else:
            return alturaD

    def liberaMemoria(self):
        self.eliminaSubarbolR(self.raiz)
        self.raiz = None

    def elimina(self, dato):
        if self.estaVacio():
            return False
        elif dato == self.raiz.dato:
            self.liberaMemoria()
            return True
        else:
            return self.eliminaR(None, self.raiz, dato)

    def eliminaR(self, Padre, aqui, dato):
        if aqui==None:
            return False
        elif dato == aqui.dato:
            self.eliminaSubarbolR(aqui)
            if aqui == Padre.izquierdo:
                Padre.izquierdo = None
            else:
                Padre.derecho = None
            return True
        elif dato < aqui.dato:
            return self.eliminaR(aqui, aqui.izquierdo, dato)
        elif dato > aqui.dato:
            return self.eliminaR(aqui, aqui.derecho, dato)

    def eliminaSubarbolR(self, aqui):
        if aqui!=None:
            self.eliminaSubarbolR(aqui.izquierdo)
            self.eliminaSubarbolR(aqui.derecho)
            print(f'Se elimina {aqui}')
            del aqui

    def muestraAmplitud(self):
        if not self.estaVacio():
            C = Cola()
            C.push(self.raiz)
            while not C.estaVacia():
                aqui = C.pop()
                print(aqui, end='')
                if aqui.izquierdo!=None:
                    C.push(aqui.izquierdo)
                if aqui.derecho!=None:
                    C.push(aqui.derecho)
