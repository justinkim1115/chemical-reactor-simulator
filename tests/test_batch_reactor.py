"""Batch Reactor 계산 함수 테스트."""

import math

import pytest

from reactor_simulator.batch_reactor import (
    calculate_concentration,
    calculate_conversion,
    simulate_batch_reactor,
)


def test_concentration_at_zero_time_is_initial_concentration() -> None:
    assert calculate_concentration(ca0=2.0, k=0.5, time=0.0) == 2.0


def test_first_order_concentration_calculation() -> None:
    assert calculate_concentration(ca0=1.0, k=0.1, time=10.0) == pytest.approx(math.exp(-1))


def test_conversion_calculation() -> None:
    assert calculate_conversion(ca0=2.0, ca=0.5) == pytest.approx(0.75)


@pytest.mark.parametrize(
    ("ca0", "k", "time"),
    [(0.0, 0.1, 1.0), (-1.0, 0.1, 1.0), (1.0, -0.1, 1.0), (1.0, 0.1, -1.0)],
)
def test_concentration_rejects_negative_inputs(ca0: float, k: float, time: float) -> None:
    with pytest.raises(ValueError):
        calculate_concentration(ca0, k, time)


def test_conversion_requires_positive_initial_concentration() -> None:
    with pytest.raises(ValueError):
        calculate_conversion(ca0=0.0, ca=0.0)


def test_simulation_includes_start_and_end_points() -> None:
    times, concentrations = simulate_batch_reactor(ca0=1.0, k=0.1, reaction_time=10.0, points=2)

    assert times == [0.0, 5.0, 10.0]
    assert concentrations[0] == 1.0
    assert concentrations[-1] == pytest.approx(math.exp(-1))
