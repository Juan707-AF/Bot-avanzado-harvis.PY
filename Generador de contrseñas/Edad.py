from datetime import date

def calcular_edad(año_nacimiento):
    año_actual = date.today().year
    return año_actual - año_nacimiento