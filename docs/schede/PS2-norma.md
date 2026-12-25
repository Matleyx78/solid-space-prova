# [PS2] `norma`

- **Agente:** codex — **Revisore:** claude
- **File:** `solid/norma.py`, `tests/test_norma.py`
- **Prova della macchina:** tecnigrafo#1174, passo 5 di G19

## Che cosa

`norma(v)`: la norma euclidea di un vettore dato come sequenza di numeri, come `float`. Con `v` vuoto solleva `ValueError`.

## Test richiesti

- `norma((3, 4)) == 5.0`, `norma((0, 0, 0)) == 0.0`
- `norma(())` solleva `ValueError`
