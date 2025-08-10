"""
3. Generar un nuevo entorno virtual (4 ptos)
Reglas:
- El nombre del entorno virtual tiene que seguir la siguiente estructura
(apellido_nombre) (mostrar captura de pantalla del entorno virtual vacío)
- Instalar las librerías del requirements.txt obtenido en el problema anterior en este nuevo entorno virtual
- Mostrar las librerías instaladas en el nuevo entorno virtual (screemshot)
- Mostrar el proceso de instalación exitoso de todas las dependencias que se
verá en la terminal sobre este nuevo entorno virtual.
- Caso: Calculadora de propinas
Crea un programa que permita ingresar el total de una cuenta en un restaurante, el porcentaje de propina
que desea dejar el cliente y el número de personas que dividirán la cuenta. El programa debe mostrar:
El monto total con propina.
El monto que debe pagar cada persona (con 2 decimales).
Un mensaje será personalizado, indicará si el monto individual supera los 100
soles, mostrando un mensaje de advertencia si es el caso.
Entrada esperada (por input):
Total de la cuenta: float
Porcentaje de propina: float
Número de personas: int
Salida ejemplo (output):
Monto total con propina: S/. 230.00
Cada persona debe pagar: S/. 115.00
¡Advertencia! El monto por persona supera los S/. 100
"""

cuenta = float(input("Total de la cuenta: 350"))
porcentaje_propina = float(input("porcentaje de propina: 10"))
personas = int(input("número de personas: 2"))

propina = cuenta * (porcentaje_propina / 100)
cuenta_con_propina = cuenta + propina
monto_por_persona = cuenta_con_propina / personas


print(f"\nMonto total con propina: S/. {cuenta_con_propina:.2f}")
print(f"Cada persona debe pagar: S/. {monto_por_persona:.2f}")