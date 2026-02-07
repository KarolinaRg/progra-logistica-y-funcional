#Ejercicio 1 # #Datos de Entrada
ventas = [
    ("Ana", "Enero", "Laptop", 2, 15000),
    ("Luis", "Enero", "Mouse", 10, 250),
    ("Ana", "Febrero", "Laptop", 1, 15000),
    ("Luis", "Febrero", "Teclado", 5, 800),
    ("Ana", "Enero", "Mouse", 3, 250)
    
]
#Actividad 1:Calcular el total de ingresos por empleado
ingresos_por_empleado = {}
for venta in ventas:
    empleado, _,_, cantidad, precio = venta
    ingreso = cantidad * precio
    if empleado in ingresos_por_empleado:
        ingresos_por_empleado[empleado] += ingreso
    else:
        ingresos_por_empleado[empleado] =ingreso
print ("Ingresos por empleado:", ingresos_por_empleado)

#Actividad 2: Obtener un conjunto con los productos unicos vendidos
productos_unicos = set(venta[2] for venta in ventas)
print("Productos unicos vendidos:", productos_unicos)

#Actividad 3:Crear un diccionario con el total de ingresos por mes
ingresos_por_mes = {}
for venta in ventas:
    _, mes, _, cantidad, precio = venta
    ingreso = cantidad * precio
    if mes in ingresos_por_mes:
        ingresos_por_mes[mes] += ingreso
    else:
        ingresos_por_mes[mes] = ingreso
print ("Ingresos por mes:", ingresos_por_mes)

#Actividad 4:Determinar que empleado genero mayores ingresos 
empleado_max_ingreso = max(ingresos_por_empleado, key=ingresos_por_empleado.get)
max_ingreso = ingresos_por_empleado[empleado_max_ingreso]
print("Empleado con mayores ingresos:", empleado_max_ingreso, "con ingresos de", max_ingreso)