# Control de asistencia y notas de estudiantes
total_estudiantes = 0
aprobados = 0
reprobados_nota = 0
reprobados_asistencia = 0
continuar = "S"
while continuar.upper() == "S":
    nombre = input("Nombre del estudiante: ")
    clases_programadas = int(input("Total de clases programadas: "))
    clases_asistidas = int(input("Total de clases asistidas: "))
    nota = float(input("Calificación final (0-100): "))
    asistencia = (clases_asistidas * 100) / clases_programadas
    print("\n--- RESULTADO ---")
    print("Estudiante:", nombre)
    print("Asistencia: {:.2f}%".format(asistencia))
    print("Nota:", nota)
    if asistencia < 80:
        condicion = "REPROBADO POR ASISTENCIA"
        reprobados_asistencia += 1
    elif nota < 51:
        condicion = "REPROBADO POR NOTA"
        reprobados_nota += 1
    else:
        condicion = "APROBADO"
        aprobados += 1
    print("Estado:", condicion)
    total_estudiantes += 1
    continuar = input("\n¿Desea registrar otro estudiante? (S/N): ")
    print()
print("\n===== RESUMEN FINAL =====")
print("Total de estudiantes:", total_estudiantes)
print("Aprobados:", aprobados)
print("Reprobados por nota:", reprobados_nota)
print("Reprobados por asistencia:", reprobados_asistencia)
if total_estudiantes > 0:
    porcentaje_aprobados = (aprobados * 100) / total_estudiantes
else:
    porcentaje_aprobados = 0
print("Porcentaje de aprobados: {:.2f}%".format(porcentaje_aprobados))
print("===== FIN DEL PROGRAMA =====")