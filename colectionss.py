# Para crear un alista se usan []
# creamos la lista myfruitlist y dentro de ella guardamos:
my_fruit_list = ['Apple', 'Banana', 'Cherry']
# Imprimiros el tipo de la lista 

print(type(my_fruit_list))
print(my_fruit_list)

# Imprimimos el primer valor de la lista my_fuit_list:
print(my_fruit_list[0])
# Imprimimos el primer valor de la lista my_fuit_list:
print(my_fruit_list[1])
# Imprimimos el primer valor de la lista my_fuit_list:
print(my_fruit_list[2])

my_fruit_list[2] = 'Orange'

print(my_fruit_list[2])

print(my_fruit_list)

# Tupla
my_final_answer_tuple = ('Apple', 'Banana', 'Pineapple')
print(my_final_answer_tuple)
print(type(my_final_answer_tuple))

print(my_final_answer_tuple[0])
print(my_final_answer_tuple[1])
print(my_final_answer_tuple[2])


# Para crear un diccionario se utiliza {} y dentro se va a crear una clave y un valor
# estos van separados por : y luego cada calve:valor se separa por ,
my_final_answer_dictionary = {
    'Akua' :'apple',
    'Saanvi' : 'banana',
    'Paulo' : 'pinapple'
}
print(my_final_answer_dictionary)
print(type(my_final_answer_dictionary))

print(my_final_answer_dictionary['Akua'])
print(my_final_answer_dictionary['Saanvi'])
print(my_final_answer_dictionary['Paulo'])