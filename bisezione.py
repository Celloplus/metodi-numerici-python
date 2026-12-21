"""Metodo di bisezione: trova uno zero di f in [a, b].

Condizioni: f continua in [a, b] e f(a), f(b) di segno opposto.
"""


def bisezione(f, a, b, tol=1e-6, max_iter=100, mostra=False):
    """Restituisce (zero approssimato, numero di passi).

    Si ferma quando l'errore massimo, (b - a) / 2, e' <= tol.
    """
    if a >= b:
        raise ValueError("Serve a < b.")
    if tol <= 0:
        raise ValueError("La tolleranza deve essere positiva.")

    fa, fb = f(a), f(b)
    if fa == 0:
        return a, 0
    if fb == 0:
        return b, 0
    if (fa > 0) == (fb > 0):
        raise ValueError("f(a) e f(b) devono avere segno opposto.")

    for passo in range(1, max_iter + 1):
        # 1. Punto medio
        c = (a + b) / 2
        fc = f(c)
        if mostra:
            print(f"{passo:3d}  a={a:.6f}  b={b:.6f}  c={c:.6f}  f(c)={fc:+.6f}")

        # 2. Controllo se posso fermarmi
        if fc == 0 or (b - a) / 2 <= tol:
            return c, passo

        # 3. Tengo la meta' in cui f cambia segno
        if (fa > 0) != (fc > 0):
            b = c
        else:
            a, fa = c, fc

    raise RuntimeError("Tolleranza non raggiunta: aumenta max_iter.")


if __name__ == "__main__":
    # Esempio: x^2 - 2 = 0 in [1, 2], cioe' la radice di 2
    x, passi = bisezione(lambda x: x**2 - 2, 1, 2, tol=0.01, mostra=True)
    print(f"Zero: {x:.6f} in {passi} passi")
