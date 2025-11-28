print ("hola mundo")
#esto es un comenatrio
edad = 45 #variable 

#str=string o cadena de texto
#int =enteros
#float = decimales
#bool= buleano q da V o F

nombre = "Luis"
edad = 39
altura = 1.60
esMayorDeEdad = True

#Entrada y salida de datos

print(nombre) #salida de dato
input ("ingresa su año de nacimiento:") #ingresa dato

anioDeNacimiento = input ("ingrese su año de nacimiento:")
convertidoANUmero = int(anioDeNacimiento)

print(anioDeNacimiento)



#Convertir tipo de datos

anioDeNacimiento = int(input("ingresa tu año de nacimiento :" )) #igual q econvetido antes pero te ahorras de escribir 1 línea
print(type(anioDeNacimiento)) #para 1977saber q tipo de dato es


#Operaciones matemáticas
resultado = 2 + 3
print(resultado)

potencia = 2**2 #pongo el número los 2 asteriscos y la potencia a la q quiero elevar
print(potencia)

division = 10 // 5 #van las 2 barras para q devuelva 1 entero sino te da con decimal
print(division)

resto = 4 % 2 #da cero
print(resto)

#Operadores relacionales da como Res True o False (booleano)
result = 5 > 3
print(result)

#result = 5!= 2 #esto sería distinto
#result = 5 == 2 #esto sería q es igual a 

#Operadores lógicos q son and y or

licencia = True
(edad >= 18) and (licencia)  # TRUE, para q esta expresion se cumpla, las 2 tienen q ser verdaderas

not(edad >= 18 and licencia) # FALSE, para negar toda la expresión

cursarEnOtra = True
edad > 18 or cursarEnOtra #True, cumple 1 de las 2 condiciones

#Condicionales IF

#if condicion : 
 #   condicion
  #  resultado 

puntuacion = int(input("ingrese una nota - (0-10)"))

if puntuacion >= 9:
    print("Excelente")
elif puntuacion >= 7:
    print ("Muy bueno")
else:
    print ("seguí intentado")

#Bucle FOR - itera en lo valores para ver el objeto

#range(stop) 10 #me da los valores de 0 a 10 menos 1, va hasta el 9
#range(start, stop) 2 - 11 #desde donde empieza hasta donde termina
#range(start, stop, step) 2 - 11 -- 2 #acá va hasta el 10 de 2 en 2 
    
#q imprima de 0 a 10 y q vaya de 2 en 2
for i in range(0, 21, 2): #la i es de iteracion pero puede ir cualquier nombre de la variable
    print(i)
for i in range(11, 0, -1): #cuenta para atrás
    print(i)

for i in range(11):
    if i == 5:
        break     #cuando llegue a la posición 5 q se termine, cuando cumpla la condición termina el bucle de repetición
    print(i)

for i in range(12):
    if i == 5:
        continue  # me sale el nro pero q continue con el range
    print(i)

#CLASE 3

i = 1

while i <= 5:  # recorre hasta q le digo q pare, es 1 bucle
    print(i)
    i = i + 1  #para q sume sino queda clavado en 1 infinitamente
                #i += 1 es lo mismo

#listas [] #se puede modificar

mi_lista = ['Argentina', 200, True]
            #0,1,2
#siempre empieza en la posición cero, sería el índice cero
print (mi_lista [0])

mi_lista.append(5000) #agrego un valor a la lista al final
mi_lista.insert(1, "Países Bajos") #en la pos 1 me pone lo q agregué
print (mi_lista)

for i in mi_lista:
    print(i)  #reccore mi lista e imprime hasta q termina
              #muestra los datos de mi lista


#tuplas () #inmutable, no cambia. Ej el DNI, no cambia

mi_tupla = ("Celeste", 200, "Rojo")

print(mi_tupla[1]) #imprime el 200

mi_tupla[1] = 400
print(mi_tupla) #no lo cambia xq es inmutable, para eso hay q hacer 1 nueva con ese valor


#diccionario {} #tiene claves

persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 34
}

print(persona["apellido"])  #accedo a 1 key

print(persona.keys{})  #accedo a todas las keys
print(persona.values{})  #accedo a los valores
print(persona.items{})  #accede a todos de 1 solo comando


#Funciones  ejecutan 1 bloque de código q se puede eutilizar a lo largo del programa

def saludo() #def + nombre dela función + ()
    print('Hola')

saludo() #acá llamo a la función para q imprima, si no pongo esta línea no imprime
saludo()  #acá la reutilizado, con está línea igual a la otra


def saludo (nombre):
    print(f'Hola {nombre}')  #imprime el hola con el nombre almacenado en la variable
          # el f permite concantenar varios tipos de datos en 1 sola línea
saludo('Nati')   
saludo('Raúl')  #reuso la func, ahora saludo a otro

#para q devuelva un valor

def saludo (nombre):
    return f'Hola (nombre)'  #le devuelvo el saludo x ej

print(saludo('Nati'))  #para poder visualizar en consola



#Modularizar las funciones, separa  las ordenes. Func anidadas
def sumar(a , b):
    return a + b 

def calculadora_simple(operacion , a , b ):
    if operacion == 'sumar':
        return sumar(a,b)
    else:
        return 'operación no válida'

print(calculadora_simple("sumar", 7,3))
      #variable       opración y los números q quiero q sume, o sea q me da 10



#Manejo de excepciones

try:                  #con este try except puedo captar el error x si alguien quiere dividir x cero
    resultado = 0/0
except ZeroDivisionError as e:  # error tal q no me permite dividir x cero
    print(f 'Error: (e)')


try:
    numero = int('abc')
except ValueError as e:
    print(f 'Error: (e)')  #acá se fija si metí nros o letras y da eror
                           # si en vez de letra pongo nros, no da error xq el valor es correcto
                           #y x pantalla no sale nada, quiere decir q está bien

try:
    numero = int(123)
    print(numero)        #imprime los nros
except ValueError as e:
    print(f 'Error: (e)') #no da error xq puse nros y no letras


persona = {
    "nombre" : "Jaime",
    "edad" : 34
}

try:
    print(persona['documento'])  #q imprima 1 clave no existe
except KeyError as e:            #pero si en vez de documento pongo nombre entonces funciona
    print('la clave no existe')  # y muestra "Jaime"

 




