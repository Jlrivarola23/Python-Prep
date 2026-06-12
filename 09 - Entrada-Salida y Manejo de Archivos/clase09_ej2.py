import sys
# Comprobación de seguridad, ejecutar sólo si se recibe 3 argumentos
if len(sys.argv) == 2:
    import datetime
    import os
    marca_de_tiempo = datetime.datetime.now()
    marca_de_tiempo = int(datetime.datetime.timestamp(marca_de_tiempo))

    #temperatura = sys.argv[1]
    #humedad = sys.argv[2]
    lluvia = sys.argv[1]
    temperatura = input('Ingrese la temperatura en grados centígrados')
    humedad = input('Ingrese el porcentaje de humedad')

    try:
        float(temperatura)
        float(humedad)
    except ValueError:
        print("ERROR: Los valores de temperatura y humedad deben ser numéricos")
        sys.exit(1)

    if lluvia not in ('True', 'False'):
        print("ERROR: El valor de lluvia debe ser 'True' o 'False'")
        sys.exit(1)

    linea = str(marca_de_tiempo) + ',' + temperatura + ',' + humedad + ',' + lluvia

    with open('clase09_ej2.csv', 'a') as logs_lluvia:
        logs_lluvia.write(linea+'\n')

else:
    print("ERROR: Introdujo una cantidad de argumentos distinta de tres (3)")
    print('Ejemplo: clase09_ej1.py <temperatura> <humedad> <True o False>')
