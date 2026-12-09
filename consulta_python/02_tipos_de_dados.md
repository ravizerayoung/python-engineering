# Tipos de dados e conversões

| Tipo | Significado | Exemplo |
|---|---|---|
| `int` | Inteiro | `10` |
| `float` | Número de ponto flutuante | `9.81` |
| `str` | Texto | `"Motor"` |
| `bool` | Valor lógico | `True`, `False` |

| Função | Utilidade | Exemplo |
|---|---|---|
| `int()` | Converter para inteiro | `int("10")` → 10 |
| `float()` | Converter para ponto flutuante | `float("2.5")` → 2.5 |
| `str()` | Converter para texto | `str(10)` → "10" |
| `type()` | Consultar o tipo | `type(10)` → int |

```python
massa = 12.5
print(type(massa))  # <class 'float'>
```

Use ponto para decimais. `int(3.9)` resulta em 3 (trunca em direção a zero); `int("3.9")` gera erro.
