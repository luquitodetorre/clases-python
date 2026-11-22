def mayor_que_10 (numero:int):
    return numero > 10


def suma_numeros (n:int):
    resultado = 0
    for i in range(n+1):
         resultado += i
    return resultado


def pares (n:int):
    for i in range(n+1):
        if i%2 == 0:
            print(i)


def potencia(x:int , y:int):
    resultado = 1
    for i in range (y):
        resultado *= x
    return resultado


if __name__ == "__main__":
    print(potencia(5,3))
