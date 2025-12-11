#Função que não retorna valor e que não tem parâmetros

def ex():
    print("Estudando funções")
#Chamar a função
ex()

#função que não retorna valor mas recebe parâmetro
def somar(a,b):
    print("Valor: ",a + b)
a = int(input("Entre com o primeiro numero: "))
b = int(input("Entre com o segundo valor: "))
somar(a, b)


#Função que retona o valor
def  mult(v1, v2):
    return v1 * v2
resultado = mult(5 ,6)
print("Produto: ",resultado)