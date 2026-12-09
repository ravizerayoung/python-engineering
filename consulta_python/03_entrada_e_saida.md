# Entrada e saída

| Comando | Função |
|---|---|
| `input()` | Receber texto digitado pelo usuário |
| `print()` | Exibir informações no terminal |
| `float(input())` | Receber um número, inclusive decimal |
| `int(input())` | Receber um número inteiro |

```python
nome = input("Digite seu nome: ")
print(nome)

massa = float(input("Digite a massa em kg: "))
print(massa)
```

`input()` sempre retorna texto. Converta antes de fazer cálculos. Digite decimais com ponto. Entradas inválidas podem gerar erros; aprenderemos a tratá-los posteriormente.
