# Datos de entrada
asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

# Actividad 1: Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron
asignaturas_alumnos = {}
for asistencia in asistencias:
    asignatura, alumno, _ = asistencia
    if asignatura in asignaturas_alumnos:
        asignaturas_alumnos[asignatura].add(alumno)
    else:
        asignaturas_alumnos[asignatura] = {alumno}
print("Asignaturas y alumnos que asistieron:", asignaturas_alumnos)

# Actividad 2: Calcular cuántos días distintos asistió cada alumno
dias_asistencia_alumno = {}
for asistencia in asistencias:
    _, alumno, fecha = asistencia
    if alumno in dias_asistencia_alumno:
        dias_asistencia_alumno[alumno].add(fecha)
    else:
        dias_asistencia_alumno[alumno] = {fecha}
dias_distintos_por_alumno = {alumno: len(fechas) for alumno, fechas in dias_asistencia_alumno.items()}
print("Días distintos que asistió cada alumno:", dias_distintos_por_alumno)

# Actividad 3: Identificar al alumno con mayor número de asistencias totales
asistencias_por_alumno = {}
for asistencia in asistencias:
    _, alumno, _ = asistencia
    if alumno in asistencias_por_alumno:
        asistencias_por_alumno[alumno] += 1
    else:
        asistencias_por_alumno[alumno] = 1
alumno_max_asistencias = max(asistencias_por_alumno, key=asistencias_por_alumno.get)
max_asistencias = asistencias_por_alumno[alumno_max_asistencias]
print("Alumno con mayor número de asistencias:", alumno_max_asistencias, "con", max_asistencias, "asistencias")