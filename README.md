# Chemical Reactor Simulator

화학공학 학생이 기본 반응기 계산을 연습할 수 있도록 만든 Python 프로젝트입니다. V1에서는 **1차 반응 A -> B의 Batch Reactor**만 다룹니다. 웹 UI, CSTR, PFR은 아직 포함하지 않습니다.

## 사용 식

일정 부피의 Batch Reactor에서 1차 반응 `A -> B`가 일어날 때 A의 농도는 다음과 같습니다.

```text
CA(t) = CA0 * exp(-k * t)
```

- `CA(t)`: 시간 `t`에서의 A 농도 [mol/L]
- `CA0`: A의 초기 농도 [mol/L]
- `k`: 반응속도상수 [1/s]
- `t`: 반응 시간 [s]

전환율은 다음 식으로 계산합니다.

```text
X = (CA0 - CA) / CA0
```

`X`는 무차원 값이며, 0은 반응 전 상태, 1은 완전 전환을 의미합니다.

## 설치

Python 3.10 이상을 권장합니다.

```bash
python -m venv .venv
```

Windows PowerShell에서 가상환경을 활성화합니다.

```powershell
.venv\Scripts\Activate.ps1
```

필요한 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

## 실행

아래는 초기 농도 1.0 mol/L, 속도상수 0.1 1/s, 반응 시간 20 s의 예입니다.

```bash
python main.py --ca0 1.0 --k 0.1 --time 20
```

터미널에 최종 A 농도와 전환율이 출력되고, 시간에 따른 `CA` 그래프가 열립니다.

## 테스트

```bash
pytest
```

## 프로젝트 구조

```text
.
├── main.py                         # 명령줄 실행
├── requirements.txt                # 필요한 패키지
├── src/reactor_simulator/
│   ├── batch_reactor.py             # 계산 로직
│   └── plotting.py                  # 그래프 로직
└── tests/
    └── test_batch_reactor.py        # 단위 테스트
```
