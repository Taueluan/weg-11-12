#Função que retorna mais de um valor ou uma "tupla"
def operacoes(n1, n2):
    return n1 * n2, n1 + n2, n1 - n2
print (operacoes(4,2))

#função "type" para ter certeza que é tuple
def operacoes(n1, n2):
    return n1 * n2, n1 + n2, n1 - n2
resultado = operacoes(4,2)
print(type(resultado))

#desempacotar a tupla
produto, adicao, subtracao = operacoes(4,2)
print (produto)
print(adicao)
print(subtracao)
