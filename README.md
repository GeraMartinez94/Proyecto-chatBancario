# Proyecto-chatBancario

## Descripción
**Proyecto-chatBancario** es un chatbot desarrollado en Python que simula un asistente virtual bancario llamado **Telmo**.  
El programa permite a los usuarios realizar consultas y operaciones básicas, como revisar su saldo, pagar facturas, consultar sucursales y solicitar turnos.

---

## Funcionalidades principales

- **Inicio de sesión por DNI**: el usuario se autentica mediante su número de documento.  
- **Consulta de saldo**: muestra el saldo actual disponible.  
- **Consulta de facturas vencidas**: lista los servicios pendientes de pago.  
- **Pago de facturas**: permite seleccionar y pagar facturas de forma individual (si hay saldo suficiente).  
- **Consulta de sucursales**: muestra las sucursales organizadas por zona.  
- **Solicitud de turno**: asigna aleatoriamente un día y horario disponibles.  

---

## Estructura del proyecto

```
Proyecto-chatBancario/
│
├── chatbot_bancario.py      # Archivo principal del programa
├── README.md                # Documentación del proyecto
└── requirements.txt         # Dependencias necesarias 
```

---

## Requisitos

- **Python 3.8 o superior**
- Librerías estándar:
  - `random`
  - `datetime` *(opcional si se amplían funciones de fechas)*

No se requieren librerías externas para la versión básica.

---

## Ejecución del programa

1. Clona el repositorio o descarga los archivos:
   ```bash
   git clone https://github.com/tuusuario/Proyecto-chatBancario.git
   ```
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el chatbot con:
   ```bash
   python chatbot_bancario.py
   ```

---

## Flujo de uso

1. El chatbot solicita el **DNI** del usuario.
2. Muestra un menú con opciones:
   ```
   1. Consultar saldo
   2. Consultar facturas de servicios vencidas
   3. Pagar facturas
   4. Consultar sucursales
   5. Solicitar un turno
   ```
3. El usuario elige una opción y Telmo responde según corresponda.
4. Al finalizar, el usuario puede elegir si desea continuar o salir del sistema.

---

## Estructura de datos de usuario

Cada usuario se almacena como un diccionario con la siguiente estructura:

```python
{
  'Nombre': 'Marcelo',
  'Apellido': 'Cortés',
  'Dni': 26344067,
  'Cuenta': '409662-9',
  'FacturasAdeudadas': [
      {'Servicio': 'Electricidad', 'Vencimiento': '25-02-2023', 'Valor': 2747},
      {'Servicio': 'Telefonía Móvil', 'Vencimiento': '16-02-2023', 'Valor': 2174}
  ],
  'Saldo': 3790
}
```

---

## Autor

**Gerardo Martinez**  
Proyecto educativo desarrollado para practicar lógica de programación y estructuras de datos en Python.
