"""Стиль «tween»: мультяшный персонаж, у которого вместо рук и ног маскот Claude Code.

Шаблон tween_scene.html — готовая анимация на canvas (4 фона, смена эмоций, глитч).
Qwen для неё ничего не пишет: из сцены берётся только заголовок (подпись сверху),
а рот персонажа двигается по lip_curve (реальная озвучка). Поэтому стиль работает
даже на слабой 3B-модели и не ломается из-за плохого HTML.
"""
import json
import re
from pathlib import Path

_TPL = (Path(__file__).parent / "tween_scene.html").read_text(encoding="utf-8")


def build(scene: dict, index: int = 0, lip_curve: list | None = None, fps: int = 15) -> str:
    caption = re.sub(r"[<>]", "", scene.get("text", "") or "")[:80]
    cfg = {
        "caption": caption,
        # каждая сцена бота начинает с «своего» фона: круги → шахматка → лучи → конфетти
        "t0": (index % 4) * 1.5,
        "lip": [float(x) for x in (lip_curve or [0.0])],
        "fps": int(fps),
        # вторая «петля» (сцены 5-6) — с глитчем, как в оригинале
        "glitch": (index // 4) % 2 == 1,
    }
    payload = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    return _TPL.replace("__CFG__", payload)
