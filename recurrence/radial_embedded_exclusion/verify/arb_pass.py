"""Validated orbit geometry, index tests, radial control and static projection."""

import flint
from profile_arb import ctx, Profile, check, B
from period_arb import period
from radial_arb import upper, lower
from projection import projection
from tables import table
import sys
from pathlib import Path


def certify(folder):
    check(ctx.prec in (160, 224), "unapproved precision")
    print("flint", flint.__version__, "bits", ctx.prec, flush=True)
    limits = {
        101: ("0.3143", "0.3145"),
        150: ("0.2126", "0.2128"),
        200: ("0.1286", "0.1289"),
    }
    for key in (101, 150, 200):
        star = Profile(key)
        star.certify()
        W = period(star)
        a, b = map(B, limits[key])
        check(a * a < W and W < b * b, "edge bracket")
        zero = upper(star)
        if key != 200:
            alpha = lower(star, W)
            check(zero * alpha < 1, "gap lower control")
            print(
                "REJECT no-gap-mode",
                key,
                "coupling",
                alpha,
                "strict crossing",
                flush=True,
            )
        if key != 101:
            check(zero <= B(".606") and upper(star, W) < 1, "upper estimates")
            if key == 150:
                P = projection(star, 1, 384, 64)
                check(P[0][0] > B(".8") and P[-1][0] < B(".213"), "projection coverage")
                # Negated strict comparisons avoid skipping ambiguous boundary cells.
                selected = [
                    v[0] for l, h, v in P if not (l > B(".801") or h < B(".209"))
                ]
                check(
                    len(selected) > 0 and min(selected) > B(".35"),
                    "projection lower bound",
                )
                print(
                    "k=3/2 radial trace cosine squared on (edge,0.8] >=",
                    min(selected),
                    flush=True,
                )
            table(key, folder / f"{key}.bin")
        print("PASS Arb", key, flush=True)


if __name__ == "__main__":
    certify(Path(sys.argv[1]))
