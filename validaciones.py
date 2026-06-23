# Corrobora hasta que el texto no este vacio
def validar_texto_no_vacio(texto):
    return texto is not None and texto.strip() != ""


# Devuelve False y None si no es correcto
def validar_entero_positivo(valor_texto):
    try:
        numero = int(valor_texto)
        if numero <= 0:
            return False, None
        return True, numero
    except ValueError:
        return False, None
    
# Pide el texto hasta que sea correcto
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if validar_texto_no_vacio(texto):
            return texto
        print("Error: el campo no puede estar vacio. Intente nuevamente.")

# Valida un entero positivo
def pedir_entero_positivo(mensaje):
    while True:
        valor = input(mensaje)
        es_valido, numero = validar_entero_positivo(valor)
        if es_valido:
            return numero
        print("Error: debe ingresar un numero entero positivo. Intente nuevamente.")
