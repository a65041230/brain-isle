"""把一批整段配音切成「音檔拼盤」（audio sprite）對照表。

不剪檔、不轉檔：遊戲只載入每批一個 MP3，再照對照表的起訖秒數播放其中一段。
切點來源：Magnific 的逐字時間軸（timing/<批次>.json）抓大概位置，
再用 WAV 音量找附近最安靜的地方，避免切到字尾。

用法：python build_sprite.py <WAV 資料夾>
輸出：sprite.json（所有台詞的起訖秒數）、cut_report.txt（每個切點的音量檢查）、
      preview.html（直接用瀏覽器打開，逐句試聽切割結果）
"""
import json
import re
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
FRAME = 0.01        # 每 10 毫秒算一次音量
SPEECH_OVER_FLOOR = 8   # 比背景底噪大聲 8 dB 以上才算在說話（底噪＝最安靜的 10% 音量）
PAD_START = 0.05    # 每句開頭多留一點，避免吃掉第一個字
PAD_END = 0.2       # 每句結尾多留一點尾音


def load_db(wav_path):
    with wave.open(str(wav_path), 'rb') as w:
        rate = w.getframerate()
        pcm = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64)
    hop = int(rate * FRAME)
    n = len(pcm) // hop
    rms = np.sqrt(np.mean(pcm[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9
    db = 20 * np.log10(rms / rms.max())
    return db, len(pcm) / rate, float(np.percentile(db, 10))


def clean(text):
    return re.sub(r'\[[^\]]*\]|\s', '', text)


def line_spans(lines, words):
    """照字數把時間軸上的字對回每一句台詞。
    回傳每句（開始, 結束）秒數，以及墊底句的開始秒數（沒有就是 None）。"""
    spans, wi = [], 0
    for _, text in lines:
        need, got, start, end = len(clean(text)), 0, None, None
        while got < need and wi < len(words):
            piece = clean(words[wi]['text'])
            if piece:
                start = words[wi]['startSeconds'] if start is None else start
                end = words[wi]['endSeconds']
                got += len(piece)
            wi += 1
        if got != need:
            raise SystemExit(f'對不上：「{text}」時間軸字數 {got}，台詞字數 {need}')
        spans.append((start, end))
    tail = next((w['startSeconds'] for w in words[wi:] if clean(w['text'])), None)
    return spans, tail


def quietest(db, t0, t1):
    """在 t0～t1 之間找最安靜的 0.1 秒，回傳它中間的（秒數, 平均音量 dB）。
    用 0.1 秒平均，才不會把字裡面短暫的停頓（例如「塔」的爆破音前）當成句子間隔。"""
    smooth = np.convolve(db, np.ones(10) / 10, mode='same')
    a, b = max(0, int(t0 / FRAME)), min(len(db), int(t1 / FRAME) + 1)
    i = a + int(np.argmin(smooth[a:b]))
    return i * FRAME, float(smooth[i])


def trim(db, t0, t1, speech_db):
    """把 t0～t1 頭尾的安靜部分修掉，再加上前後留白。"""
    a, b = int(t0 / FRAME), min(len(db), int(t1 / FRAME))
    loud = np.where(db[a:b] > speech_db)[0]
    if not len(loud):
        return t0, t1
    s = max(t0, (a + loud[0]) * FRAME - PAD_START)
    e = min(t1, (a + loud[-1] + 1) * FRAME + PAD_END)
    return round(s, 3), round(e, 3)


def main(wav_dir):
    data = json.loads((HERE / 'lines.json').read_text(encoding='utf-8'))
    sprite, report = {}, []
    for batch, lines in data['batches'].items():
        tfile, wav = HERE / 'timing' / f'{batch}.json', Path(wav_dir) / f'{batch}.wav'
        if not tfile.exists() or not wav.exists():
            report.append(f'{batch}: 還沒產生，略過')
            continue
        db, dur, floor = load_db(wav)
        speech_db = floor + SPEECH_OVER_FLOOR
        spans, tail = line_spans(lines, json.loads(tfile.read_text(encoding='utf-8'))['words'])
        cuts = [0.0]
        # 墊底句只是讓最後一句有完整尾音，切掉不用
        bounds = list(zip(spans, spans[1:])) + ([(spans[-1], (tail, None))] if tail else [])
        for (_, end), (nxt, _) in bounds:
            # 時間軸的句尾有時會晚 0.5 秒左右，所以往前多找一點
            t, level = quietest(db, max(cuts[-1] + 0.3, end - 0.6), nxt + 0.3)
            cuts.append(t)
            flag = 'OK' if level < floor + 3 else '注意：切點不夠安靜，可能切到字'
            report.append(f'{batch} 切點 {t:6.2f}s  音量 {level:6.1f} dB  {flag}')
        report.append(f'{batch} 底噪 {floor:.1f} dB，說話門檻 {speech_db:.1f} dB')
        if not tail:
            cuts.append(dur)
        for i, (lid, text) in enumerate(lines):
            if lid.startswith('_'):
                continue    # 錄壞的段落，用後面批次重錄的版本
            s, e = trim(db, cuts[i], cuts[i + 1], speech_db)
            sprite[lid] = {'file': f'audio/{batch}.mp3', 'start': s, 'end': e, 'text': text}
    (HERE / 'sprite.json').write_text(json.dumps(sprite, ensure_ascii=False, indent=1), encoding='utf-8')
    (HERE / 'cut_report.txt').write_text('\n'.join(report) + '\n', encoding='utf-8')
    page = (HERE / 'preview_template.html').read_text(encoding='utf-8')
    (HERE / 'preview.html').write_text(page.replace('/*SPRITE*/{}', json.dumps(sprite, ensure_ascii=False)), encoding='utf-8')
    print(f'{len(sprite)} 句寫入 sprite.json 和 preview.html')
    print('\n'.join(report))


if __name__ == '__main__':
    main(sys.argv[1])
