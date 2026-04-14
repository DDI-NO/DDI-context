from __future__ import annotations

from collections import defaultdict

from context_builder.normalizer import Variable


def partition_by_domain(variables: list[Variable]) -> dict[str, list[Variable]]:
    grouped: dict[str, list[Variable]] = defaultdict(list)
    for variable in variables:
        grouped[variable.domain].append(variable)

    return dict(grouped)
