# Se crea la lista my_mixed_type_list donde se guardan distintos tipos de datos
my_mixed_type_list = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

# El ciclo for se encarga de mirar todos los elementos de la lista
for item in my_mixed_type_list:
    # En esta impresion se van a mostrar cada unos de los val;ores de la lista y el tipo de dato
    print('{} is of the data typee {}'.format(item,type(item)))

