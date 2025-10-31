import random

mensaje = "omatopopih"

clave = [random.randint(0, 1) for _ in mensaje]

def XOR  (mensaje, clave):
    encriptado= ""

    for i in range(len(mensaje)):
        encriptado += chr(ord (mensaje[i]) ^ int(clave[i]))
    return encriptado
encriptado = XOR(mensaje, clave)
desencriptado = XOR(encriptado, clave)


print(mensaje)
print(clave)
print(encriptado)
print(desencriptado)
