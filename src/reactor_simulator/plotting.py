"""Batch Reactor 결과를 그리는 함수."""

import matplotlib.pyplot as plt


def plot_concentration(times: list[float], concentrations: list[float]) -> None:
    """시간에 따른 A 농도 그래프를 표시합니다.

    Args:
        times: 시간 데이터 [s].
        concentrations: A 농도 데이터 [mol/L].

    Returns:
        None. Matplotlib 창에 그래프를 표시합니다.
    """
    if len(times) != len(concentrations):
        raise ValueError("시간 데이터와 농도 데이터의 개수가 같아야 합니다.")
    if not times:
        raise ValueError("그래프 데이터가 비어 있습니다.")

    plt.figure(figsize=(8, 5))
    plt.plot(times, concentrations, color="tab:blue", linewidth=2, label="CA")
    plt.xlabel("Time [s]")
    plt.ylabel("Concentration CA [mol/L]")
    plt.title("Batch Reactor: First-Order Reaction A -> B")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()
