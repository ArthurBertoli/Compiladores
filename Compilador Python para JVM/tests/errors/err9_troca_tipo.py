# Erro semantico: troca de tipo da variavel apos a primeira atribuicao
# Python aceita (tipagem dinamica), mas a linguagem compilada nao:
# o slot da JVM tem tipo fixo em tempo de compilacao.
x = 10
x = "abc"
print(x)
