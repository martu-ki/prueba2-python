from random import randint

limite_inferior = int(input("Ingrese el limite inferior: "))
limite_superior = int(input("Ingrese el limite superior: "))
if limite_inferior >= limite_superior:
    print("El limite inferior debe ser menor que el limite superior.") 
else:
    print("Los limites son válidos.") 

    numero_aleatorio = randint(limite_inferior, limite_superior)

    if numero_aleatorio % 2 != 0:
        if numero_aleatorio +1 <= limite_superior:
            numero_final = numero_aleatorio + 1
        else:
            numero_final = numero_aleatorio - 1
    else:
        numero_final = numero_aleatorio

    intentos = 1
    adivino = False

    intento1 = 0
    intento2 = 0
    
    while intentos <= 3 and adivino == False:
        intento = int(input(f"intento {intentos}: "))

        if intento == numero_final:
            adivino = True
            print("¡Felicidades! Has adivinado el número.")
        else:
            if intento < numero_final:
                print("El número es mayor.")
            else:
                print("El número es menor.")
            if intentos == 1:
                intento1 = intento
            elif intentos == 2:
                intento2 = intento
            
                distancia1 = abs(numero_final - intento1)
                distancia2 = abs(numero_final - intento2)

                print("Te dare una pista:")
                if distancia1 < distancia2:
                    print("El numero q buscas esta más cerca de", intento1,"que de", intento2)
                elif distancia2 < distancia1:
                    print("El numero q buscas esta más cerca de", intento2,"que de", intento1)
                else:
                    print("Ambos intentos estuvieron igual de cerca.")
        intentos += 1

    if adivino == False:
        print("Perdiste. El número correcto era:", numero_final)
        

