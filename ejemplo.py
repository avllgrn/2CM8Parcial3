from subprocess import run

def funcion(a, b):
    if b>=1:
        print(f'{a} * funcion({a}, {b-1})')
        c = a * funcion(a, b-1)
        print(f'Se retorna {c}')
        return c

    print(f'\n{1}')
    return 1

if __name__ == '__main__':
    run('cls', shell=True)

    a = int(input('Dame a '))
    b = int(input('Dame b '))

    print('\n\n', funcion(a, b) )
