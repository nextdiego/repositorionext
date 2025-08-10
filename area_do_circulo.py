# Importa da biblioteca math: pow (exponenciação)
from math import pow

# Variável que define o valor de pi (π)
pi = 3.14159

# Define uma função chamada que recebe um parâmetro raio
def area_circulo(raio):
    # Calcula a área do círculo usando a fórmula: A = π * r²
    # Usamos as funções pi e pow da biblioteca math
    area = pi * pow(raio, 2)
    # Retorna a área formatada com 4 casas decimais
    return f'A={area:.4f}'
