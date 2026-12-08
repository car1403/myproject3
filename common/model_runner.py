"""02 공통 연결·기록 준비 코드. 학습자는 단원과 랩의 프롬프트를 작성합니다."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from .providers import generate, get_model_id

ROOT = Path(__file__).resolve().parents[1]

def call_model(prompt, version="연습", provider="openai", instructions=""):
    """01처럼 실제 모델에 한 번 요청하고 답변 문자열을 반환합니다."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise SystemExit("모델에 보낼 입력을 작성하세요.")
    if not isinstance(instructions, str):
        raise SystemExit("공통 지시는 문자열로 작성하세요.")
    full_prompt = f"[공통 지시]\n{instructions}\n\n[사용자 입력]\n{prompt}" if instructions else prompt
    if provider not in ("openai", "gemini", "qwen", "kt", "lg"):
        raise SystemExit("provider는 openai, gemini, qwen, kt 중 하나를 선택하세요.")
    model = get_model_id(provider)
    path = ROOT / "outputs/prompt-runs.jsonl"
    try:
        path.parent.mkdir(exist_ok=True)
        with path.open("a", encoding="utf-8"):
            pass
    except OSError:
        raise SystemExit("outputs 기록 경로와 쓰기 권한을 확인하세요. 요청 전 멈췄습니다.") from None
    script = Path(sys.argv[0]).resolve()
    record = {
        "lab": script.parent.name,
        "source": str(script.relative_to(ROOT)) if script.is_relative_to(ROOT) else script.name,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": version, "mode": provider, "model": model,
        "prompt": full_prompt, "input": prompt, "instructions": instructions,
    }
    try:
        print(f"실제 모델 연결: {provider} / {model or '모델 ID 설정 필요'} / {version}")
        mode, model, answer = generate(provider, prompt, "", instructions=instructions)
    except SystemExit as error:
        record.update(status="error", error=str(error))
        _save(path, record)
        raise
    record.update(mode=mode, model=model, status="answered", answer=answer)
    _save(path, record)
    return answer

def _save(path, record):
    try:
        with path.open("a", encoding="utf-8") as log:
            log.write(json.dumps(record, ensure_ascii=False) + "\n")
    except OSError:
        if "answer" in record:
            print("저장하지 못한 답변:", record["answer"])
        raise SystemExit("기록 저장에 실패했습니다. 화면 결과를 보관하고 저장 공간을 확인하세요.") from None

def show_result(version, prompt, example):
    # 이전 옵션형 호출을 사용하는 참고 코드와도 호환됩니다.
    from .providers import select_provider
    print(call_model(prompt, version=version, provider=select_provider()))
