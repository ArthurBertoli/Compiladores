# Compilador Python → JVM

Trabalho final da disciplina de **Compiladores** (Udesc). É um compilador escrito em **C**, com **Flex** e **Bison**, para um subconjunto da linguagem Python. Ele gera código **Jasmin**, que o montador Jasmin transforma em bytecode executado pela **JVM**.

```
programa.py ──► Flex (léxico) ──► Bison (sintático, AST) ──► análise semântica ──► geração de código ──► output.j
                                                                                                      │
                                                                               jasmin output.j ──► Programa.class ──► java Programa
```

## O que a linguagem aceita

- Variáveis `int`, `float` (double na JVM) e `string`, com tipo inferido na primeira atribuição.
- Expressões aritméticas, relacionais e lógicas.
- `if` / `elif` / `else`, `while` e `for ... in`.
- Funções com `def` e `return`, procedimentos sem retorno e recursão (fatorial, Fibonacci).
- Arrays nativos da JVM (`[0] * n`, `array(float, [...])`).
- Listas dinâmicas (`ArrayList`) com `append`, `pop`, indexação e `len`.
- Variáveis globais e `import math`.
- `print` de qualquer tipo.

## Erros detectados

O compilador para com uma mensagem de linha e coluna nos seguintes erros (testes em `tests/errors/`):

| Teste | Erro |
|---|---|
| `err1_lexico` | identificador inválido (`1a`) |
| `err2_sintatico` | erro de sintaxe |
| `err3_var_nao_declarada` | variável usada antes de ser declarada |
| `err4_tipo_incompativel` | operação entre tipos incompatíveis (`int + string`) |
| `err5_aridade` | função chamada com número errado de argumentos |
| `err6_sem_import` | uso de `math` sem `import math` |
| `err7_indice_invalido` | índice que não é `int` |
| `err8_return_fora` | `return` fora de função |
| `err9_troca_tipo` | troca do tipo da variável depois da primeira atribuição |

## Estrutura

| Arquivo | Função |
|---|---|
| `src/lexer.l` | analisador léxico (Flex) |
| `src/parser.y` | gramática e construção da AST (Bison) |
| `src/ast.c` | árvore sintática abstrata |
| `src/symtab.c` | tabela de símbolos com escopos |
| `src/semantic.c` | verificação de tipos, declarações e aridade |
| `src/codegen.c` | geração de código Jasmin |
| `src/main.c` | linha de comando |
| `tests/` | 7 programas de teste com a saída esperada e 9 programas com erro |
| `RELATORIO.pdf` | relatório do trabalho (gramática, especificações e exemplos) |
| `roteiro apresentação.pdf` | roteiro da apresentação |

## Como compilar e executar

Requisitos: `gcc`, `flex`, `bison`, `jasmin` e Java. No Ubuntu, por exemplo: `sudo apt install build-essential flex bison jasmin-sable default-jdk`.

```bash
make                                    # gera o executável pycomp
./pycomp tests/test3_funcoes_recursao.py
jasmin output.j
java Programa

# mostra a tabela de tokens, a AST e a tabela de símbolos
./pycomp tests/test3_funcoes_recursao.py --tokens --ast --symtab

make run FILE=tests/test2_controle.py   # compila, monta e executa
make test                               # roda todos os testes positivos e negativos
```

Os testes positivos comparam a saída da JVM com os arquivos `.expected`. Os negativos passam quando o compilador recusa o programa.
