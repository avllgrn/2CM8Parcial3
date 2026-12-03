from subprocess import run

def contDescRecursivo(n):
    print(f'{n}')

    if n>0:
        contDescRecursivo(n-1)

def contAscRecursivo(n):
    if n>0:
        contAscRecursivo(n-1)

    print(f'{n}')

if __name__ == '__main__':
    run('cls', shell=True)

    n = int(input('Dame n '))
    print('\n\n')

    contDescRecursivo( n )
    print('\n\n')

    contAscRecursivo( n )
    print('\n\n')
