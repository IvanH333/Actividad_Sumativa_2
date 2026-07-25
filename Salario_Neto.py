#Programa para calcular salario neto
salario_bruto = float(input("Salario bruto: "))
porcentaje = float(input("% de impuesto: "))
deducciones = float(input("Deducciones: "))
impuesto = salario_bruto * (porcentaje / 100)
salario_neto = salario_bruto - impuesto - deducciones
print("El salario neto es:", salario_neto)