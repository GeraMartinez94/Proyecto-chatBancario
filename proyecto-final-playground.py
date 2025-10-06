
import random
import datetime

usuarios = [
    {'Nombre': 'Marcelo', 'Apellido': 'Cortés', 'Dni': 26344067, 'Cuenta': '409662-9', 
     'FacturasAdeudadas': [{'Servicio': 'Electricidad', 'Vencimiento': '25-02-2023', 'Valor': 2747}, 
                           {'Servicio': 'Telefonía Móvil', 'Vencimiento': '16-02-2023', 'Valor': 2174}], 
     'Saldo': 3790},
    {'Nombre': 'Shelby', 'Apellido': 'Roberts', 'Dni': 38729016, 'Cuenta': '406417-6', 
     'FacturasAdeudadas': [{'Servicio': 'Agua', 'Vencimiento': '22-02-2023', 'Valor': 5870}], 
     'Saldo': 27545},
]

sucursales = {
    "Oeste": ["Merlo", "Castelar", "Ramos Mejía"],
    "Norte": ["Martínez", "San Isidro", "Vicente López"],
    "Sur": ["Quilmes", "Lanús", "Avellaneda"],
    "Caba": ["Belgrano", "Palermo", "Recoleta"],
}


def buscarUsuarioPorDni(nroBuscado):
    print("\nBuscando usuario...")
    for usuario in usuarios:
        if usuario['Dni'] == nroBuscado:
            print(f"Usuario encontrado: {usuario['Nombre']} {usuario['Apellido']}")
            return usuario
    print("Usuario no encontrado.")
    return None

def consultarSaldo(usuario):
    print(f"\nTu saldo actual es: ${usuario['Saldo']}")

def consultarFacturas(usuario):
    print("\nFacturas adeudadas:")
    if not usuario['FacturasAdeudadas']:
        print("No tienes facturas pendientes.")
    else:
        for factura in usuario['FacturasAdeudadas']:
            print(f"Servicio: {factura['Servicio']}, Vencimiento: {factura['Vencimiento']}, Valor: ${factura['Valor']}")

def pagarFacturas(usuario):
    print("\nPagando facturas...")
    if not usuario['FacturasAdeudadas']:
        print("No tienes facturas pendientes.")
        return
    
    saldo = usuario['Saldo']
    facturas = usuario['FacturasAdeudadas']
    facturas_pagadas = []
    for factura in facturas[:]:
        if saldo >= factura['Valor']:
            saldo -= factura['Valor']
            facturas_pagadas.append(factura)
            usuario['FacturasAdeudadas'].remove(factura)
        else:
            print(f"No tienes saldo suficiente para pagar {factura['Servicio']} (${factura['Valor']})")
    
    usuario['Saldo'] = saldo

    if facturas_pagadas:
        print("\nResumen de pagos realizados:")
        for f in facturas_pagadas:
            print(f"Servicio: {f['Servicio']}, Valor: ${f['Valor']}")
        print(f"Nuevo saldo: ${usuario['Saldo']}")
    else:
        print("No se realizaron pagos.")

def consultarSucursales():
    print("\nSucursales disponibles:")
    for zona, lugares in sucursales.items():
        print(f"{zona}: {', '.join(lugares)}")

def sacarTurno():
    horarios = ["10:00", "11:00", "12:00", "15:00", "16:00"]
    turno = random.choice(horarios)
    print(f"\nTu turno fue asignado a las {turno} hrs.")

print("\n**¡Hola! Soy Telmo, tu asistente virtual**")

dni_ingresado = int(input("Por favor, ingresa tu DNI: "))
usuarioActual = buscarUsuarioPorDni(dni_ingresado)

if usuarioActual:
    print(f"\n¡Hola {usuarioActual['Nombre']}! ¿En qué puedo ayudarte hoy?")
    
    continuar = "SI"
    while continuar.upper() == "SI":
        opcion = input("""
Ingrese el número de opción que desea:

1. Consultar saldo
2. Consultar facturas de servicios vencidas
3. Pagar facturas
4. Consultar sucursales
5. Solicitar un turno
>>>>>>>>>>>>: """)
        
        if opcion == "1":
            consultarSaldo(usuarioActual)
        elif opcion == "2":
            consultarFacturas(usuarioActual)
        elif opcion == "3":
            pagarFacturas(usuarioActual)
        elif opcion == "4":
            consultarSucursales()
        elif opcion == "5":
            sacarTurno()
        else:
            print("Opción inválida, por favor ingrese un número del 1 al 5.")

        continuar = input("\n¿Deseas realizar otra operación? (SI/NO): ")

print("\n**¡Gracias por utilizar el servicio de autogestión!**")
