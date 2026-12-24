# [PS1] `distanza`

- **File:** `solid/distanza.py`, `tests/test_distanza.py`
- **Prova della macchina:** tecnigrafo#1174, G19

## Che cosa

`distanza(p, q)`: la distanza euclidea fra due punti dati come sequenze di coordinate, come `float`; con un numero di coordinate diverso solleva `ValueError`.

## Test richiesti

- `distanza((0, 0), (3, 4)) == 5.0`, `distanza((1, 2, 3), (1, 2, 3)) == 0.0`
- `distanza((0, 0), (0, 0, 1))` solleva `ValueError`
