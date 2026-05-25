print("hablame")
# Clasificacion clientes
 # Datos 
sesiones = [
    ["A", 300, 12],  # Cliente A
    ["B", 180, 8], # Cliente B
    ["C", 30, 1], # Cliente C
    ["D", 120, 5], # Cliente D
    ["E", 90, 4], # Cliente E
    ["F", 50, 2], # Cliente F
]     

# Definimos
def clasificar_sesion(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto 🟢"
    elif duracion < 60 or clics < 3:
        return "Bajo 🔴"
    else:
        return "Medio 🟡"
# Imprimimos

def generar_informe(sesiones):
    print ("📊Informe de Compromiso de Cliente")
    print ("***********************************")
    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        nivel = clasificar_sesion(duracion, clics)
        print (f"Cliente {id_cliente}: {nivel}") 
        
 # Ejecutamos       
generar_informe(sesiones)
    