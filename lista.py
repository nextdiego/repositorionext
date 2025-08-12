import random

lista_colaboradores = ['Ana Carolina', 'Ana Rita', 'André Correia', 'André Filipe', 'Cesar', 'Diego', 'Eduardo Albuquerque', 'Eduardo', 'Esdras', 'Gean Carlo', 'Italo', 'Jamilly', 'João Henrique', 'João Paulo', 'Larissa', 'Laura', 'Laís', 'Leandro', 'Luiz', 'Margaret', 'Mariana', 'Martha', 'Rammon', 'Victor']
desafios = list(range(1001, 1025))

random.shuffle(lista_colaboradores)
random.shuffle(desafios)

resultado = dict(zip(lista_colaboradores, desafios))

""" print(resultado) """

my_dict = {
'Laís': 1024,
'Leandro': 1017, 
'Victor': 1019,
'Mariana': 1001, 
'Ana Rita': 1013,
'João Henrique': 1009,
'Cesar': 1007,
'Italo': 1015,
'Margaret': 1008, 
'André Filipe': 1018,
'Rammon': 1022,
'Laura': 1004,
'João Paulo': 1012,
'Larissa': 1010,
'Diego': 1002, 
'Jamilly': 1006,
'Luiz': 1020,
'Gean Carlo': 1011, 
'Esdras': 1021,
'Ana Carolina': 1014,
'Eduardo': 1023,
'André Correia': 1005,
'Eduardo Albuquerque': 1016, 
'Martha': 1003
}

sorted_dict = dict(sorted(my_dict.items(), key=lambda item: item))

print(sorted_dict)

print("Encerrando aplicação...")