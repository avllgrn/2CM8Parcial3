from subprocess import run
from random import randrange
from Clases.ClaseLSE import LSE

if __name__ == '__main__':
    run('cls', shell=True)

    L = LSE()

    for i in range(randrange(10)):
        x = randrange(10)
        print(f'Se inserta {x}')
        L.insertaPrimero(x)
        L.muestraLista()

    for dato in L:
        print(dato, end='')
    print('\n\n')

    print(f'Hay {L.cuentaNodos()} nodo(s)')
    print(f'Hay {len(L)} nodo(s)')
    print('\n\n')

    for i in range(len(L)):
        x = randrange(10)
        print(f'¿Está {x} en L? {L.busca(x)}')
        print(f'¿Está {x} en L? {x in L}')
    print('\n\n')

    e = int(input('Cuál borras? '))
    while e in L:
        L.elimina(e)
    print()
    print(L)
    print()

    while not L.estaVacia():
        print(f'Sale {L.eliminaUltimo()}')
        print(L)
    print('\n\n')

    print()
    print(L)
    print()

    for i in range(10):
        d = randrange(100)
        print(f'Se inserta {d}')
        L.inserta(d)
        print()
        print(L)
        print()

    print('\n\nFin de programa\n\n')
