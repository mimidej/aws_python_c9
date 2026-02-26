# Creamos un avariable my_string y dentro de ella guardamos el texto this is a STRING
my_string = "This is a STRING"

# Imprimimos el valor de la viarable my_string
print(my_string)

# Impriminmos el tipo de dato de la variable my_string
print(type(my_string))

print(my_string + " is the data type" + str(type(my_string)))

# Creamos la variable  
firstString = "water"
# Creamos la variable  
secondString = "fall"
# Creamos la variable secondstring 
thirdString = firstString + secondString
# Impriomimo el valpr de la variable thirdstring
print(thirdString)

# Creamos la variable name y usando la funcion input  vamos almacenar lo que escriba el usuario0 por consola
name = input("What is your name? ")

# Imprimimos el valor de la variable name 
print(name)


#Creamos la variariable color que almacenara el valor que el ususrio ingrese a consola
color = input("Whats your favourite color?")
#Creamos la variariable color que almacenara el valor que el ususrio ingrese a consola
animal = input("Whats your favourite animal?")

### Para IMPRIMIR USANDO FORMAT VAMOS A PONER UN {} POR CADA  variable 
# y el format va aponer el valor de la variables 
# en el orden que las estamso usando
print("{}, you like a {} {}!".format(name,color,animal))

