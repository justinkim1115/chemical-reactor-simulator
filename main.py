"""Batch Reactor Simulator 실행 파일."""

import argparse
import sys
from pathlib import Path


# 설치하지 않은 상태에서도 src 폴더의 패키지를 불러올 수 있게 합니다.
sys.path.insert(0, str(Path(__file__).parent / "src"))

from reactor_simulator.batch_reactor import (  # noqa: E402
    calculate_concentration,
    calculate_conversion,
    simulate_batch_reactor,
)
from reactor_simulator.plotting import plot_concentration  # noqa: E402


def main() -> None:
    """명령줄 입력을 받아 Batch Reactor를 계산하고 그래프를 표시합니다."""
    parser = argparse.ArgumentParser(description="1차 반응 Batch Reactor Simulator")
    parser.add_argument("--ca0", type=float, required=True, help="초기 농도 CA0 [mol/L]")
    parser.add_argument("--k", type=float, required=True, help="반응속도상수 k [1/s]")
    parser.add_argument("--time", type=float, required=True, help="반응 시간 t [s]")
    args = parser.parse_args()

    try:
        final_ca = calculate_concentration(args.ca0, args.k, args.time)
        conversion = calculate_conversion(args.ca0, final_ca)
        times, concentrations = simulate_batch_reactor(args.ca0, args.k, args.time)
    except ValueError as error:
        parser.error(str(error))

    print(f"Final CA: {final_ca:.6f} mol/L")
    print(f"Conversion X: {conversion:.6f} ({conversion * 100:.2f}%)")
    plot_concentration(times, concentrations)


if __name__ == "__main__":
    main()
