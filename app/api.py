# 01의 api.py와 같은 역할입니다. 실제 요청과 응답을 담당합니다.
# 중복 연결 코드를 줄이기 위해 최상위 common/model_runner.py의 call_model을 사용합니다.
# common/providers.py에서 OpenAI.responses.create / Gemini / Ollama 실제 호출을 확인할 수 있습니다.
# 02의 .env를 읽으며 연결 실패는 오류로 안내합니다.
# pathlib와 sys는 Python 기본 기능이므로 별도 설치하지 않습니다.
import sys
from pathlib import Path

ROOT = next(parent for parent in Path(__file__).resolve().parents
            if (parent / "common" / "model_runner.py").is_file())
sys.path.insert(0, str(ROOT))
from common.model_runner import call_model
