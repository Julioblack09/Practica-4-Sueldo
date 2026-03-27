# ----------- CONSTANTES -----------

PORC_TSS = 0.0591
PORC_BONO = 0.10

# ----------- DATOS -----------


print("CALCULADORA DE SUELDO NETO\n")


empleado = input("Nombre del empleado: ")
edad_emp = int(input("Edad: "))

salario_bruto = float(input("Digite el salario bruto mensual: "))

# Validación
if salario_bruto <= 0:
    print("Error: El salario debe ser mayor que 0.")

else:

    # ----------- DESCUENTO TSS -----------

    desc_tss = salario_bruto * PORC_TSS

    # ----------- ISR -----------

    ingreso_anual = salario_bruto * 12

    if ingreso_anual <= 416220:
        impuesto_anual = 0

    elif ingreso_anual <= 624329:
        sobrante = ingreso_anual - 416220
        impuesto_anual = sobrante * 0.15

    elif ingreso_anual <= 867123:
        sobrante = ingreso_anual - 624329
        impuesto_anual = 31216 + (sobrante * 0.20)

    else:
        sobrante = ingreso_anual - 867123
        impuesto_anual = 79776 + (sobrante * 0.25)

    impuesto_mensual = impuesto_anual / 12

    # ----------- BONO -----------

    bono = 0

    aplica_bono = input("\n¿Tiene bonificación este mes? (si/no): ")

    if aplica_bono.lower() == "si":

        tiempo = int(input("Años en la empresa: "))

        if tiempo >= 1:
            bono = salario_bruto * PORC_BONO
        else:
            print("No aplica bono por antigüedad.")

    # ----------- DOBLE SUELDO -----------

    extra_navidad = 0

    doble = input("\n¿Recibe doble sueldo este mes? (si/no): ")

    if doble.lower() == "si":
        extra_navidad = salario_bruto

    # ----------- OTROS DESCUENTOS -----------

    otros = float(input("\nIngrese otros descuentos: "))

    # ----------- SUELDO NETO -----------

    salario_neto = salario_bruto - desc_tss - impuesto_mensual - otros + bono + extra_navidad

    # ----------- RESULTADOS -----------

    print("\n===============================")
    print("        RESUMEN SALARIAL")
    print("===============================")

    print(f"\nEmpleado: {empleado}")
    print(f"Edad: {edad_emp} años")

    print("\n------ INGRESOS ------")
    print(f"Sueldo Bruto: RD$ {salario_bruto:.2f}")
    print(f"Bonificación: RD$ {bono:.2f}")
    print(f"Doble Sueldo: RD$ {extra_navidad:.2f}")

    print("\n------ DESCUENTOS ------")
    print(f"TSS: RD$ {desc_tss:.2f}")
    print(f"ISR: RD$ {impuesto_mensual:.2f}")
    print(f"Otros: RD$ {otros:.2f}")

    print("\n===============================")
    print(f"SUELDO NETO: RD$ {salario_neto:.2f}")
    print("===============================\n")