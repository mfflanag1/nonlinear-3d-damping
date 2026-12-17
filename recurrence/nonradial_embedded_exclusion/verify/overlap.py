"""Additional FP runs. At every outer edge also force an interior crossing."""

import sys
from pathlib import Path
from diagnostic import Grid, check, ctx, B


def run(key, source):
    check(ctx.prec == 160 and key in (150, 200), "settings")
    cases = Path(source).read_text().splitlines()
    G = Grid(key, 6, 8, 384)
    G.outer = True
    for l, limit in [(1, 24), (2, 64)]:
        G.matrices(l, 2 * limit + 2)
        count = 0
        smallest = 10**9
        top = -1e20
        for row in cases:
            if not row.startswith(str(l) + " "):
                continue
            fields = row.split()
            om = B(fields[1])
            order = int(float(om) * 2)
            j = 1 if l == 1 else 0
            label = f"probe({order},{j})"
            # The first twelve orders are strictly below the frequency for
            # sufficiently large omega. Require an actual crossing of the probe.
            k = G.modes.index((order, j, B(".5" if l == 1 else ".25")))
            check(
                any(r[0][0][k] < om < r[-1][0][k] for r in G.samples[1:-1]), "no probe"
            )
            ans = G.scanpoint(l, om, label)
            check(ans[0] > 0, "no trace rows")
            smallest = min(smallest, ans[0])
            top = max(top, max(ans[2::2]))
            print(l, fields[1], fields[2], label, *ans, flush=True)
            count += 1
        check(
            count
            == {(150, 1): 156, (150, 2): 900, (200, 1): 240, (200, 2): 1401}[key, l],
            "edge counts",
        )
        print("overlap summary", key, l, count, smallest, top, flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]), sys.argv[2])
