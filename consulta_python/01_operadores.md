# Operadores matemáticos

| Operador | Função | Exemplo | Resultado |
|---|---|---|---|
| `+` | Adição | `10 + 3` | 13 |
| `-` | Subtração | `10 - 3` | 7 |
| `*` | Multiplicação | `10 * 3` | 30 |
| `/` | Divisão | `10 / 4` | 2.5 |
| `//` | Divisão com arredondamento para baixo | `10 // 4` | 2 |
| `%` | Resto da divisão | `10 % 4` | 2 |
| `**` | Potenciação | `10 ** 2` | 100 |
| `=` | Atribuição | `massa = 10` | Associa 10 à variável massa |

## Ordem das operações

Parênteses, potências, multiplicações/divisões (incluindo `//` e `%`), adições/subtrações. Operações de mesma prioridade geralmente são avaliadas da esquerda para a direita; potências são avaliadas da direita para a esquerda.

```python
resultado = (2 + 3) * 4  # 20
quadrado = 5 ** 2       # 25
raiz = 25 ** 0.5        # 5.0
```

Não divida por zero. Use `**` para potência, não `^`.
