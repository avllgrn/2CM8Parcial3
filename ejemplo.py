from subprocess import run

def factorial(n):
    print(f'Recibo {n}')
    if n>1:
        return n * factorial(n-1)

    return n

if __name__ == '__main__':
    run('cls', shell=True)

    n = int(input('Dame n '))
    print('\n\n')

    print( f'f = {factorial( n )}' )
    print('\n\n')
