
  #Paso 1: Definir el valor actual del euro y dolar con respecto al peso Mxn 
tipo_cambio_eur_a_mxn = 23.7  #En un caso mas realista habria que tomar estos datos desde una base actualizada o API
tipo_cambio_usd_a_mxn = 20.75 #En un caso mas realista habria que tomar estos datos desde una base actualizada o API

  #Paso 2: Solicitar al usuario el tipo de cambio de conversión (euro a Mex o Dolar a Mex)
tipo_conversion = input("Ingrese la moneda de origen para la conversión (EUR/USD) ")
  #Paso 3: Solicitar al usuario el monto a convertir
monto_a_convertir = float(input("Ingrese el monto a convertir: "))
 
#Paso 4: Realizar la conversión utilizando el tipo de cambio correspondiente
#Paso 5: Mostrar el resultado de la conversion al usuario  

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion EUR a MXN es:",resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("el resultado de la conversion de USD a MXN es:",resultado)
else : 
    print("No está disponible este tipo de conversion actualmente")