import sys

if len(sys.argv) < 2:
    print("ERROR: Se requiere al menos un parámetro")
    print('Ejemplo: ejemplo_clase.py <parametro>')
    sys.exit(1)

print('El Nombre del script es', sys.argv[0])
print('El primer parametro es', sys.argv[1])
