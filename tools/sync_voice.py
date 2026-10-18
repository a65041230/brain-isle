#!/usr/bin/env python3
"""把配音成品同步進遊戲。

來源：voice-samples/brain-isle-v1/（audio/*.mp3 與 sprite.json，見該資料夾 README）
目的：
  - brain-isle/voice/audio/*.mp3：遊戲要載入的整批音檔
  - brain-isle/brain-isle.html 裡 VOICE_SPRITE 那一段：每句台詞在哪個檔、幾秒到幾秒
    （直接寫進 HTML，不另外讀 JSON，這樣用 file:// 開也不會因為讀不到檔而壞掉）

用法：重錄或新增台詞、重跑 build_sprite.py 之後執行
    python tools/sync_voice.py
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "voice-samples" / "brain-isle-v1"
HTML = ROOT / "brain-isle" / "brain-isle.html"
DEST = ROOT / "brain-isle" / "voice"
BEGIN, END = "// VOICE_SPRITE_BEGIN（tools/sync_voice.py 自動產生，不要手改）", "// VOICE_SPRITE_END"


def main() -> None:
    sprite = json.loads((SRC / "sprite.json").read_text(encoding="utf-8"))
    used = sorted({v["file"] for v in sprite.values()})

    (DEST / "audio").mkdir(parents=True, exist_ok=True)
    for old in (DEST / "audio").glob("*.mp3"):
        if f"audio/{old.name}" not in used:
            old.unlink()
    for f in used:
        shutil.copy2(SRC / f, DEST / f)

    # 只留播放需要的欄位；秒數到小數第二位就夠
    rows = [f'  {json.dumps(k)}: [{json.dumps(v["file"])}, {v["start"]:.2f}, {v["end"]:.2f}, {json.dumps(v["text"], ensure_ascii=False)}],'
            for k, v in sprite.items()]
    block = BEGIN + "\nconst VOICE_SPRITE = {\n" + "\n".join(rows) + "\n};\n" + END

    html = HTML.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
    if not pattern.search(html):
        raise SystemExit(f"{HTML} 裡找不到 VOICE_SPRITE 標記")
    HTML.write_text(pattern.sub(lambda _: block, html), encoding="utf-8")
    print(f"已同步 {len(sprite)} 句、{len(used)} 個音檔到 {DEST}")


if __name__ == "__main__":
    main()
