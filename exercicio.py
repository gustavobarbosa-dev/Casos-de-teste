condicoes = [
    "Usuário é maior de idade?",
    "Tem conta ativa?",
    "Possui limite de crédito?",
    "É cliente premium?"
]

def gerar_casos_de_teste(condicoes):
    if not condicoes:
        return [[]]
    
    primeira_condicao = condicoes[0]
    resto_dos_casos = gerar_casos_de_teste(condicoes[1:])
    
    resultado = []
    
    for caso in resto_dos_casos:
        resultado.append([(primeira_condicao, True)] + caso)
        resultado.append([(primeira_condicao, False)] + caso)
        
    return resultado

casos_totais = gerar_casos_de_teste(condicoes)

print(f"Número total de casos de teste: {len(casos_totais)}\n")
print("Exemplos de casos gerados:")

for caso in casos_totais:
    print(caso)