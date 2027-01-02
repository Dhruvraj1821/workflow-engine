import pytest

from app.graph import CycleError, UnknownDependencyError, topological_order


def test_simple_chain_runs_in_dependency_order():
    steps = {"fetch": [], "process": ["fetch"], "notify": ["process"]}
    order = topological_order(steps)
    assert order.index("fetch") < order.index("process") < order.index("notify")


def test_independent_steps_can_appear_in_either_order():
    steps = {"a": [], "b": [], "c": ["a", "b"]}
    order = topological_order(steps)
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("c")


def test_unknown_dependency_raises():
    steps = {"a": ["ghost"]}
    with pytest.raises(UnknownDependencyError):
        topological_order(steps)


def test_two_step_cycle_raises():
    steps = {"a": ["b"], "b": ["a"]}
    with pytest.raises(CycleError) as exc_info:
        topological_order(steps)
    assert exc_info.value.steps_in_cycle == {"a", "b"}


def test_self_dependency_raises():
    steps = {"a": ["a"]}
    with pytest.raises(CycleError):
        topological_order(steps)