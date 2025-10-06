valores = [
    10,
    3 + 2j,
    3.14,
    "Hola, Mundo",
    True,
    [1, 2, 3],
    (4, 5, 6),
    { "chave": "valor" },
    {7, 8, 9},
    None
]

for valor in valores:
    print(f"Valor: {valor} - Tipo: {type(valor)}")