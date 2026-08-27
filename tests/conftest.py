"""pytest가 src 패키지를 찾도록 경로를 설정합니다."""

import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
