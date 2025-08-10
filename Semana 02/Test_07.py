"""
Requisitos:

1. Crear dos variables para los valores de nombre, profesión y ciudad
2. Crear 2 variables para a remuneración de enero y febrero (más de 1500)
3. Crear 1 variable donde se sumará el ingreso de los dos meses de enero y febrero
4. Mostrar en pantalla el mensaje de:

"Hola soy 'nombre' mi profesión es 'profesión' y mi remuneración acumulada es de 'remuneración_total''"
"""

nombre = "Silvana"
profesión = "Economista"
ciudad = "Lima"

enero = 2300
febrero = 1900
ingreso = enero + febrero

print("Hola, mi nombre es {}, mi profesión es {}, soy de la ciudad de {} y mi remuneración acumulada es de {}".format(nombre,profesión,ciudad,ingreso))
