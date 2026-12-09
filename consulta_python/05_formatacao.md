# Formatação de resultados — f-strings

```python
massa = 12.345678
print(f"A massa é {massa:.2f} kg")
# A massa é 12.35 kg
```

| Sintaxe | Significado |
|---|---|
| `f"..."` | String formatada |
| `{massa}` | Insere o valor da variável |
| `{massa:.1f}` | Uma casa decimal |
| `{massa:.2f}` | Duas casas decimais |
| `{massa:.3f}` | Três casas decimais |

A formatação arredonda a apresentação, sem modificar o valor armazenado. Sempre indique a unidade de medida quando necessário.
