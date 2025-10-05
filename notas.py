def media(lista_de_notas):
    if not lista_de_notas:
        return 0
    return sum(lista_de_notas) / len(lista_de_notas)

def maior(lista_de_notas):
    if not lista_de_notas:
        return None
    return max(lista_de_notas)

def menor(lista_de_notas):
    if not lista_de_notas:
        return None
    return min(lista_de_notas)