# # Se va a crear un validador para saber si podemos podemos o 
# # no entrar a una fiesta si se es mayor de edad
# edad = int(input('Ingrese su edad: '))
# # Convertimos la variable edad a entero porque la input solo lee strings

# dinero = int(input('Ingrese su dinero: '))


# if edad >= 18 and dinero >= 600:
#     print('Puede ingresar a la fiesta!')
# else:
#     print('Usted es menor de edad, no puede entrar a la fiesta')
 
 
# Condicional con multiples comparaciones 

# dinero = int(input('Escriba el dinero con el que cuenta: '))
# if dinero < 100 :
#     print('Le compro unas galletas :)')
# elif dinero >= 100 and dinero <= 200 :
#     print('Le compro unos chocolates :))')
# elif dinero > 200 and dinero <= 300 :
#     print ('Le compro un peluche ')
# else:
#     print('Le compro una moto xdxd')
 
 
# userReply = input("Do you need to ship a package? (Enter yes or no) ")
# if userReply == "yes":
#     print("We can help you ship that package!")
# else:
#     print("Please come back when you need to ship a package. Thank you.")
 
 
 
userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")