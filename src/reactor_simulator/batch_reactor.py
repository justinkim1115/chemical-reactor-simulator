"""1차 반응 A -> B를 위한 Batch Reactor 계산 함수."""

from __future__ import annotations

import math


def calculate_concentration(ca0: float, k: float, time: float) -> float:
    """주어진 시간에서 A의 농도를 계산합니다.

    1차 반응의 Batch Reactor 식: CA = CA0 * exp(-k * t)

    Args:
        ca0: A의 초기 농도 [mol/L]. 0보다 커야 합니다.
        k: 반응속도상수 [1/s]. 0 이상이어야 합니다.
        time: 반응 시간 [s]. 0 이상이어야 합니다.

    Returns:
        주어진 시간의 A 농도 CA [mol/L].
    """
    _validate_inputs(ca0, k, time)
    return ca0 * math.exp(-k * time)


def calculate_conversion(ca0: float, ca: float) -> float:
    """A의 전환율을 계산합니다.

    Args:
        ca0: A의 초기 농도 [mol/L]. 0보다 커야 합니다.
        ca: 시간 경과 후 A의 농도 [mol/L]. 0 이상이어야 합니다.

    Returns:
        A의 전환율 X [-]. 0은 미반응, 1은 완전 전환을 뜻합니다.
    """
    if ca0 <= 0:
        raise ValueError("초기 농도 CA0는 0보다 커야 합니다.")
    if ca < 0:
        raise ValueError("농도 CA는 0 이상이어야 합니다.")
    if ca > ca0:
        raise ValueError("농도 CA는 초기 농도 CA0보다 클 수 없습니다.")

    return (ca0 - ca) / ca0


def simulate_batch_reactor(ca0: float, k: float, reaction_time: float, points: int = 100) -> tuple[list[float], list[float]]:
    """그래프용 시간과 A 농도 데이터를 계산합니다.

    Args:
        ca0: A의 초기 농도 [mol/L]. 0보다 커야 합니다.
        k: 반응속도상수 [1/s]. 0 이상이어야 합니다.
        reaction_time: 총 반응 시간 [s]. 0 이상이어야 합니다.
        points: 그래프에 사용할 시간 구간 수 [-]. 1 이상이어야 합니다.

    Returns:
        시간 목록 [s]과 각 시간에서의 A 농도 목록 [mol/L].
    """
    _validate_inputs(ca0, k, reaction_time)
    if points < 1:
        raise ValueError("그래프 구간 수 points는 1 이상이어야 합니다.")

    times = [reaction_time * index / points for index in range(points + 1)]
    concentrations = [calculate_concentration(ca0, k, time) for time in times]
    return times, concentrations


def _validate_inputs(ca0: float, k: float, time: float) -> None:
    """농도, 속도상수, 시간을 검증합니다."""
    if ca0 <= 0:
        raise ValueError("초기 농도 CA0는 0보다 커야 합니다.")
    if k < 0:
        raise ValueError("반응속도상수 k는 0 이상이어야 합니다.")
    if time < 0:
        raise ValueError("반응 시간 t는 0 이상이어야 합니다.")
