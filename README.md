# Metodi numerici in Python

Metodi di analisi numerica scritti in Python, spiegati in italiano con esempi concreti.
Progetto di studio, in fase iniziale. Codice scritto con l'aiuto di Claude.

## Metodi

- [x] Bisezione (`bisezione.py`)
- [ ] Newton
- [ ] Eliminazione di Gauss

## Bisezione

Serve a trovare un punto in cui `f(x) = 0`.

1. Scegli `[a, b]` con `f` continua e `f(a)`, `f(b)` di segno opposto.
2. Calcola il punto medio `c = (a + b) / 2`.
3. Tieni la metà in cui `f` cambia segno.
4. Ripeti finché `(b - a) / 2` è minore o uguale alla tolleranza.

Esempio con `f(x) = x^2 - 2` in `[1, 2]`: `f(1) = -1` e `f(2) = 2`, quindi c'è uno zero.
Il primo punto medio è `1.5` e `f(1.5) = 0.25 > 0`, quindi si continua in `[1, 1.5]`.

Per provarlo:

```
python bisezione.py
```
