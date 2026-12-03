from subprocess import run
from Clases.ClaseArbol import Arbol

if __name__ == '__main__':
    run('cls', shell=True)
    A = Arbol()
    A.inserta(50)
    A.inserta(30)
    A.inserta(20)
    A.inserta(25)
    A.inserta(40)
    A.inserta(35)
    A.inserta(70)
    A.inserta(60)
    A.inserta(55)
    A.inserta(80)
    A.inserta(90)

    A.muestraPreOrdem()
    print()
    A.muestraPostOrdem()
    print()
    A.muestraInOrdem()
    print()
    A.muestraAmplitud()
    print()

    print(f'La altura es: {A.altura()}')
    print(f'Hay {A.cuenta()} nodos.')
    print(f'Suman {A.acumula()}.')
    print(f'Promedian {A.acumula()/A.cuenta()}.')
    print(f'El menor es: {A.menor()}')
    print(f'El mayor es: {A.mayor()}')

    x = int(input('Cual buscas? '))
    print(f'Está {x}? {A.busca(x)}, en nivel {A.profundidad(x)} ')


    print('\n\nFin del programa\n\n')
