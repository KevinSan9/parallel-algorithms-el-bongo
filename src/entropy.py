from __future__ import annotations

import math


def compute_entropy(counters: dict[str, int | float | None]) -> float:
    values = []

    for value in counters.values():
        if value is None:
            continue

        value = float(value)

        if value > 0:
            values.append(value)

    total = sum(values)

    if total == 0:
        return 0.0

    entropy = 0.0

    for count in values:
        p = count / total
        entropy += p * math.log(1 / p)

    return entropy