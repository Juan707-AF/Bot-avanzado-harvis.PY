import random

Contrasena="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

def get_password(Longitud:int):
    password = ""

    for i in range(Longitud):
        password += random.choice(Contrasena)
        
    return password
    