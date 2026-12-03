from subprocess import run

def tablaRecursiva(a, b):
    if b>1:
        tablaRecursiva(a, b-1)
    print(f'{a} x {b}\t= {a*b}')

def tabla(n):
    tablaRecursiva(n, 10)

if __name__ == '__main__':
    run('cls', shell=True)

    x = int(input('¿Que tabla quieres ver? '))
    print('\n\n')

    tabla(x)
    print('\n\n')
