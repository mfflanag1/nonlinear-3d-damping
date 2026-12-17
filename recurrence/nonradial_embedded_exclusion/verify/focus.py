"""Independent resolution near the centered compression crossing. Exploratory only."""

from diagnostic import B, Grid, check

for key in (150, 200):
    G = Grid(key, 14, 11, 320)
    G.matrices(1)
    print(
        "focus", key, "w, trace count, t and r compression extrema, least full residual"
    )
    high = 0
    low = 100
    for i in range(36, 70):
        w = G.pole * i / 40
        ans = G.scanpoint(1, w, "focus")
        print(key, i, float(w), *ans, flush=True)
        high = max(high, ans[-2])
        low = min(low, ans[-1])
    check(high > 1, "missed centered excess")
    print("focus summary", key, high, low, flush=True)
