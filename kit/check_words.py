"""動画とテキストに「使わない言葉」（kit/ng_words.md）が入っていないか調べる。
  python3 check_words.py PAGE.html 秒数 lines.json [投稿文.txt ...]
PAGE.html を0.1秒ごとに表示して画面の文字（絵文字を含む）を集め、lines.json のナレーションと、
渡した投稿文ファイルも調べる。NG が1つでもあれば終了コード1（公開しない）。注意は表示だけ。"""
import sys, os, re, json
from playwright.sync_api import sync_playwright

NG = [
 # 稼げる・もうかるの約束
 r'稼げ', r'稼ぐ', r'儲か', r'儲け', r'不労所得', r'放置で', r'寝てても', r'一攫千金', r'爆益', r'爆稼ぎ', r'即金', r'億り人',
 r'月収', r'年収', r'日給', r'月[0-9０-９一二三四五六七八九十〇]+万', r'万円稼',
 # 断定・保証
 r'必ず', r'絶対', r'確実に', r'100\s*%', r'１００％', r'保証します', r'誰でも', r'損しない', r'リスクなし', r'ノーリスク',
 # 速さ・量の誇張
 r'秒で', r'秒やん', r'即売', r'一瞬で売', r'爆売れ', r'すぐ売れる', r'売れ残りゼロ',
 # 根拠のない一番・初
 r'No\.?\s*1', r'ナンバーワン', r'日本一', r'世界一', r'業界初', r'日本初', r'世界初', r'最安', r'最高値', r'一番高く',
 # 費用ゼロの言いすぎ
 r'完全無料', r'全部無料', r'すべて無料', r'(?<!販売)手数料(なし|ゼロ|0円|０円|無料)', r'何も引かれない', r'手取りそのまま', r'一切かからない',
 # 投資・為替
 r'投資', r'資産運用', r'利回り', r'元本', r'FX', r'為替で', r'円安で(儲|稼)',
 # お金の見せびらかし
 r'札束', '💰', '💸', '🤑', '💴', '💵', '💶', '💷',
 # あおり
 r'今だけ', r'残りわずか', r'急いで', r'今すぐ登録', r'見ないと損', r'乗り遅れ',
 # 見返りで反応を集める
 r'いいねで', r'フォローで', r'フォローしたら', r'プレゼント企画', r'相互フォロー', r'拡散希望',
 # にせもの・権利
 r'偽物', r'コピー品', r'海賊版', r'レプリカ', r'ブート', r'パチモン', r'非公式グッズ', r'転売',
 # これまでのルール
 r'アプリストア', r'検索してね', r'ライバル(い|居)ない', r'ライバルゼロ', r'新登場', r'出たばかり',
]
CAUTION = [r'副業', r'副収入', r'お小遣い', r'収益', r'円安', r'知らないと損', r'損かも', r'もったいない', r'無料', r'(?<![0-9,０-９])0円', r'ゼロ円',
 r'売れた', r'売上', r'世界中', r'高く売れ', r'高値', '🪙', r'チャンス']
# 投稿文だけは案内のために使ってよい言葉（動画の中ではNG）
POST_OK = [r'アプリストア']

def find(text, pats):
    return sorted({m.group(0) for p in pats for m in re.finditer(p, text)})

def main():
    page, dur, lines = sys.argv[1], float(sys.argv[2]), sys.argv[3]; posts = sys.argv[4:]
    texts = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto('file://' + os.path.abspath(page)); pg.wait_for_timeout(300)
        seen = set()
        for i in range(int(dur * 10) + 1):
            t = i / 10
            s = pg.evaluate(f"(()=>{{document.getElementById('stage').innerHTML=frame({t});return document.getElementById('stage').innerText}})()")
            for ln in s.split('\n'):
                ln = ln.strip()
                if ln and ln not in seen: seen.add(ln); texts.setdefault('画面', []).append(ln)
        b.close()
    J = json.load(open(lines, encoding='utf-8'))
    texts['ナレーション'] = [l['read'] for l in J['lines']]
    bad = 0
    for k, arr in texts.items():
        joined = '\n'.join(arr)
        ng = find(joined, NG); ca = find(joined, CAUTION)
        if ng: bad += 1; print(f'NG [{k}]:', ' / '.join(ng))
        if ca: print(f'注意 [{k}]:', ' / '.join(ca))
    for f in posts:
        txt = open(f, encoding='utf-8').read()
        ng = [w for w in find(txt, NG) if not any(re.fullmatch(p, w) for p in POST_OK)]; ca = find(txt, CAUTION)
        if ng: bad += 1; print(f'NG [{os.path.basename(f)}]:', ' / '.join(ng))
        if ca: print(f'注意 [{os.path.basename(f)}]:', ' / '.join(ca))
    print('結果:', 'NGあり（公開しない）' if bad else 'NGなし')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
