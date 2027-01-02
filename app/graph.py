from collections import defaultdict, deque


class CycleError(Exception):
    """Raised when the steps contain a circular dependency."""

    def __init__(self, steps_in_cycle: set[str]) -> None:
        self.steps_in_cycle = steps_in_cycle
        super().__init__(f"Cycle detected among steps: {sorted(steps_in_cycle)}")


class UnknownDependencyError(Exception):
    """Raised when a step depends on a step name that does not exist."""

    def __init__(self, step_name: str, missing_dependency: str) -> None:
        self.step_name = step_name
        self.missing_dependency = missing_dependency
        super().__init__(
            f"Step '{step_name}' depends on unknown step '{missing_dependency}'"
        )


def topological_order(steps: dict[str, list[str]]) -> list[str]:
    """
    steps maps each step name to the list of step names it depends on.
    Returns one valid execution order: every dependency appears before
    anything that depends on it. Raises UnknownDependencyError if a step
    depends on a name that is not in `steps`, or CycleError if the steps
    form a circular dependency.
    """
    for step_name, dependencies in steps.items():
        for dep in dependencies:
            if dep not in steps:
                raise UnknownDependencyError(step_name, dep)

    in_degree: dict[str, int] = {}
    dependents: dict[str, list[str]] = defaultdict(list)

    for step_name, dependencies in steps.items():
        in_degree[step_name] = len(dependencies)
        for dep in dependencies:
            dependents[dep].append(step_name)

    queue: deque[str] = deque(
        name for name, degree in in_degree.items() if degree == 0
    )

    order: list[str] = []

    while queue:
        current = queue.popleft()
        order.append(current)

        for dependent in dependents[current]:
            in_degree[dependent] -= 1
            if in_degree[dependent] == 0:
                queue.append(dependent)

    if len(order) != len(steps):
        unresolved = set(steps) - set(order)
        raise CycleError(unresolved)

    return order