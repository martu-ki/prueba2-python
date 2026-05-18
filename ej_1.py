descuento_de_medicamentos = 0.0
try:
    edad = int(input("Ingrese su edad: "))
    Tramo = input("Ingrese su tramo (A, B, C o D): ").upper()


    if edad <= 30 and (Tramo == "A" or Tramo == "B"):
        descuento_de_medicamentos = 0.18
    elif edad <= 30 and (Tramo == "C" or Tramo == "D"):
        descuento_de_medicamentos = 0.12
    elif 31 <= edad <= 60 and (Tramo == "A" or Tramo == "B"):
        descuento_de_medicamentos = 0.12
    elif 31 <= edad <= 60 and (Tramo == "C" or Tramo == "D"):
        descuento_de_medicamentos = 0.08
    else:
        descuento_de_medicamentos = 0.0
except:
    print("Ingrese un valor válido.")

descuento_despacho = 0.0
if Tramo == "A" or Tramo == "B":
    descuento_despacho = 0.10
    if edad >= 55:
        descuento_despacho = 0.05
        

medicamentos = 60000
despacho = 8000
total_medicamentos = int(medicamentos - (medicamentos * descuento_de_medicamentos))
total_despacho = int(despacho - (despacho * descuento_despacho))    


print(f"El total a pagar por medicamentos es: {total_medicamentos}")
print(f"El total a pagar por despacho es: {total_despacho}")    


