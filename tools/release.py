#!/usr/bin/env python3
"""一鍵發布到公開試玩網址（Vercel），解決「改了程式卻忘記重新部署」的問題。

用法：
    python tools/release.py            # 檢查 → 建置 → 檢查離線版 → 部署 → 驗證
    python tools/release.py --dry-run  # 只做到建置與檢查，不部署

任何一步失敗就停下來，不會把有問題的版本部署出去。
Claude Artifact 是另一個發布管道，這個腳本管不到，最後會提醒。
"""
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_WWW = ROOT / "app" / "www"
SITE = "https://brain-isle.vercel.app/"


def step(title: str, cmd: list) -> None:
    print(f"\n▶ {title}")
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode != 0:
        print(f"✗ {title} 失敗，停止發布。")
        sys.exit(1)


def verify_live() -> None:
    print("\n▶ 驗證線上版本跟剛建置的一樣")
    local = (APP_WWW / "index.html").read_bytes()
    req = urllib.request.Request(SITE, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        live = resp.read()
    if live == local:
        print(f"✓ {SITE} 已經是最新版（{len(live):,} bytes）")
    else:
        print(f"✗ 線上內容（{len(live):,} bytes）跟本機建置（{len(local):,} bytes）不同，可能還在快取，稍後再跑一次驗證")
        sys.exit(1)


def main() -> None:
    py = sys.executable
    step("檢查網頁版", [py, "tools/check.py"])
    step("建置離線版 app/www", [py, "tools/build_app.py"])
    step("檢查離線版", [py, "tools/check.py", "--app"])
    if "--dry-run" in sys.argv:
        print("\n（--dry-run：不部署）")
        return
    # Windows 上 vercel 是 .cmd/.ps1，要透過 shell 才找得到
    step("部署到 Vercel", ["vercel", "deploy", "app/www", "--prod", "--yes"] if sys.platform != "win32"
         else ["cmd", "/c", "vercel", "deploy", "app/www", "--prod", "--yes"])
    verify_live()
    print("\n提醒：Claude Artifact 要另外發布（同一個網址，見 PROGRESS.md）。")


if __name__ == "__main__":
    main()
