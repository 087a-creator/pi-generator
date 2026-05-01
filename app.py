from flask import Flask, Response, render_template
from decimal import Decimal, getcontext
import time

app = Flask(__name__)

# 🔥 High-precision π using Chudnovsky algorithm
def compute_pi(n):
    getcontext().prec = n + 5  # extra precision

    C = 426880 * Decimal(10005).sqrt()
    M = 1
    L = 13591409
    X = 1
    K = 6
    S = Decimal(L)

    for i in range(1, n // 14 + 2):  # each loop ≈ 14 digits
        M = (M * (K**3 - 16*K)) // (i**3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal(M * L) / X
        K += 12

    pi = C / S
    return str(pi)


# 🔁 Continuous streaming generator
def generate_pi():
    chunk_size = 1000   # digits per chunk
    computed = 0
    pi_cache = ""

    while True:
        # Compute more digits only when needed
        if computed >= len(pi_cache):
            pi_cache = compute_pi(len(pi_cache) + chunk_size)

        # Yield next digit
        yield pi_cache[computed]
        computed += 1

        time.sleep(0.005)  # speed control


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/stream')
def stream():
    return Response(generate_pi(), mimetype='text/plain')


if __name__ == "__main__":
    app.run(debug=True)