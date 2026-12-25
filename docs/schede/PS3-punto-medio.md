# [PS3] `punto_medio`

- **Agente:** claude — **Revisore:** codex
- **File:** `solid/punto_medio.py`, `tests/test_punto_medio.py`
- **Prova della macchina:** tecnigrafo#1174, passo 5 di G19

## Che cosa

`punto_medio(a, b)`: il punto medio fra due punti dati come sequenze di coordinate, come tupla di `float`; con un numero di coordinate diverso solleva `ValueError`.

## Test richiesti

- `punto_medio((0, 0), (2, 4)) == (1.0, 2.0)`, `punto_medio((1,), (2,)) == (1.5,)`
- `punto_medio((0, 0), (0, 0, 1))` solleva `ValueError`
