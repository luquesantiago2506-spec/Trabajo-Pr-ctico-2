
# Trabajo Práctico 2: Condicionales #


# 1. Verificación de edad # 


edad = int(input("Ingrese su edad: "))
edad != float

if edad >= 18:
    print("Es mayor de edad. Puede ingresar. ")
else:
    print("No puede ingresar si es menor de edad. ")


# 2. Aprobado o desaprobado #


nota = float(input("Nota del eatudiamte: "))
redondeado = round(nota, 2)

if nota >= 6:
    print(f"Aprobado: nota {redondeado}" )
else:
    print(f"Desaprobado: haber estudiado, nota {redondeado}")


# 3. Números pares #


numero = int(input("Ingrese número par: "))

if numero % 2 == 0:
  print(f"{numero} es un número par.")
else:
  print(f"{numero} es un número impar. Por favor, ingrese un número par.")


# 4. Brecha generacional #


edad = int(input("Por favor, ingrese su edad: "))


if edad < 12:
   print("Sos un niño.")
elif 12 == edad < 19:
   print("Sos un adolescente.")
elif 19 == edad < 30:
   print("Sos un adulto joven.")
elif edad >= 30:
   print("Sos un adulto/anciano.")


# 5. Límite de carácteres # 


texto = input("Ingrese una contraseña válidad (máximo: 8 y 14 carácteres: ")

if 8 <= len(texto) < 14:
   print("Ha ingresado una contraseña correcta.")
else:
   print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")


# 6. Sesgos #


from statistics import mode, median, mean
import random
numeros_aleatorios = [random.randint(1, 100) for i in range(50)]

moda = mode(numeros_aleatorios)
mediana = median(numeros_aleatorios)
media = mean(numeros_aleatorios)

sesgo_positivo = (media > mediana > moda)
sesgo_negativo = (media < mediana < moda)
sin_sesgo = (media == mediana == moda)

print(numeros_aleatorios)

if sesgo_positivo:
    print(f"El sesgo es positivo: Media={media: .2f} > Mediana={mediana:.2f} > Moda={moda}.")
elif sesgo_negativo:
    print(f"Es sesgo es negativo: Media={media: .2f} < Mediana={mediana:.2f} < Moda={moda}.")
else:
    print(f"No hay sesgo.")


# 7. Solicitando frase o nombre#


str = input("Ingresa una palabra o frase: ")

if str and str[-1].casefold() in "aeiouáéíóú":
    print(str + "!")
else:
    print(str)


# 8. Mayúsculas (o una sola) o minúsculas #


str = input("Ingresa tu nombre: ")
numero = int(input("Ingresa un número entre 1 (mayús), 2 (minús.) y 3 (1ra letra en mayús): "))

if numero == 1:
   print(str.upper())
elif numero == 2:
   print(str.lower())
elif numero == 3:
   print(str.capitalize())
else:
   print("Por favor, ingrese un número entre 1 y 3")


# 9. ESTÁ TEMBLANDO #


magnitud = float(input("Ingresa un número de maginitud de terremoto: "))

if magnitud < 3:
   print("Muy leve (imperceptible).")
elif 3 <= magnitud < 4:
   print("Leve (perceptible).")
elif 4 <= magnitud < 5:
   print("Moderado (sentido por personas, pero generalmente no causa daños).")
elif 5 <= magnitud < 6:
   print("Fuerte (puede causar daños en estructuras pequeñas).")
elif 6 <= magnitud < 7:
   print("Muy fuerte (puede causar daños significativos).")
elif magnitud >= 7:
   print("Extremo (llamen a Dios).")
else:
   print("No has introducido nungún valor.")


# 10. Estaciones del año #


hemisferio = input("¿En qué hemisferio te encuentras (Norte o Sur)?: ")
mes = int(input("¿Qué mes es hoy (sólo el número)?: "))
dia = int(input("¿Qué día es hoy (sólo el número)?: "))


if (mes, dia) >= (12, 21) or (mes, dia) <= (3, 20):
    est_norte = "Invierno"
elif (mes, dia) >= (3, 21) and (mes, dia) <= (6, 20):
    est_norte = "Primavera"
elif (mes, dia) >= (6, 21) and (mes, dia) <= (9, 20):
    est_norte = "Verano"
else:
    est_norte = "Otoño"

if hemisferio == "Norte":
    estacion = est_norte
elif hemisferio == "Sur":
    if est_norte == "Invierno":
        estacion = "Verano"
    elif est_norte == "Verano":
        estacion = "Invierno"
    elif est_norte == "Primavera":
        estacion = "Otoño"
    else:
        estacion = "Primavera"
else:
    estacion = "Hemisferio no válido"

print(estacion)