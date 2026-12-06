# セカオク ショート動画 毎日制作キット

毎晩の自動制作で使う道具一式です。人が読むためではなく、制作を担当するClaudeが読む前提で書いています。

## 中身
- `engine/base_short_34s.html` … 34秒ショートの完成版エンジン（場面関数・字幕・上部タグ・PR注記・`seek(t)`）。新しい動画はこれをコピーして改造する
- `engine/base_60s.html` … 60秒版（場面の元ネタ）
- `assets/` … ロゴ、商品画像、アプリ画面（ストア掲載用素材）
- `render.py` … `python3 render.py PAGE.html 秒数 out.mp4`／確認用 `python3 render.py PAGE.html stills 出力先 t1 t2 …`
- `audio.py` … `python3 audio.py timeline.json bgm.wav`（ビート・効果音。形式は `examples/timeline_short_34s.json`）
- `mix.py` … `python3 mix.py lines.json clips/ video.mp4 bgm.wav out.mp4`（ナレーション合成。形式は `examples/lines_short_34s.json`）

## 必ず守ること（動画）
- 縦1080x1920・30fps、目安15〜35秒（必ず60秒未満）
- 冒頭0.5秒以内に動きと音、1コマ目からフックの文字を出す。灰色や白の空白コマを出さない
- 上部タグ（セカオク＋アプリ）を常時表示。検索窓に見える横長の白い枠は使わない
- 最下部に「【PR】セカオクのプロモーションです」と「※画面・金額は表示例、演出はイメージです。販売・価格を保証するものではありません」を常時表示
- 「検索してね」の誘導、「アプリストア」という文言、「出たばかり／新登場」系（リリース直後の時期を過ぎたら）、「必ず稼げる」系の断定は入れない
- 「ライバルいない」と言い切らない（「まだ少ない」まで）
- 金額はアプリ画面の表示例（国内5,000円／海外8,000円 など）の範囲で使い、表示例であることが分かるようにする
- 実在キャラクター・他社ロゴ・有名人は描かない

## ナレーション
- Speko の `audio.synthesize`、声は Fenrir（`google-tts:gemini-3.8-flash-lite-tts`）。instructions で演技を指定
- 数字はかな書き（はっせんえん）、「セカオク」はアプリ名としてはっきり、と指定
- 数字と「セカオク」を含む行は `audio.transcribe`（language ja）で読みを確認し、ずれたら作り直す
- 最後は「セカオク！」の叫びで締める（固定）

## パターン（毎日1つずつ変えて試す）
`experiments/log.csv` を見て、まだ試していない組み合わせを優先する。1本で変えるのは主に1〜2項目にして、何が効いたか分かるようにする。
- hook: 損かも型 / あるある質問型 / 金額先出し型 / 禁止型（まだ国内で売ってるの？）/ 結果から見せる型
- structure: あるある→海外→メリット / 海外→国内比較 / 1商品の売れるまで / メリット3連打だけ
- length: 15秒 / 25秒 / 35秒
- tone: ドパガキ全開 / ささやき・秘密 / 実況 / 落ち着いた説明
- item: 1/7フィギュア / アクスタ / ロボフィギュア / 複数
- cta_end: ロゴ＋セカオク叫び / 国内より海外 / ここだけの話

### 訴求テーマ（2026-12-07追加・担当者の指摘より）
12/3〜12/7は5本とも「国内より海外が高い（価格差）」の訴求で、見た目もハイテンション系が続いた。台本の中身そのものを変えて試す。
- theme: 価格差 / 英語ゼロで出品（自動翻訳） / 発送かんたん（郵便局でQR） / 海外の「探してます」リクエスト / ウレAIで相場チェック / 出品3ステップのやり方 / 押し入れ整理・推し活資金 / 海外ファンが日本のグッズを探している / よくある不安に答えるQ&A（英語・発送・トラブル）
- ルール:
  - 価格差テーマは7本のうち2本まで。ほかの日は価格差を主役にしない（金額は出さないか、脇役にとどめる）
  - tone は同じものを2日続けない。ハイテンション系（ドパガキ全開・実況）が続いたら、次は ささやき・秘密 / 落ち着いた説明 など落ち着いた方を選ぶ
  - テーマを変える日は、それ以外の項目（hook・structure など）はなるべく前の回と同じにして、テーマの効果が分かるようにする
  - テーマに合う素材は assets/ の画面を使う（翻訳=s05_translate、発送=s07_ship、リクエスト=s04_request、ウレAI=row_*・s03_home、出品=s01_detail・s03_home）。売上画面はMIREIの表示例しかないので、売上を見せるときはMIREIを使う
- 記録: log.csv の other_change の先頭に「theme=○○」と書く（例: theme=発送かんたん・tone=落ち着いた説明）

## 投稿まわり
- 完成動画は `videos/YYYY-MM-DD_short.mp4` に置き、main に push。公開URLは
  `https://raw.githubusercontent.com/team-sekaoku/sekaoku-media/main/videos/<ファイル名>`
- このリポジトリは公開。置いた動画はURLを知っていれば見られるので、承認前の素材を他に置かない
- Buffer 組織「My organization」、YouTube「SEKAOKU」channelId `6b11fe4e8541f09ecb395595`、TikTok「sekaoku」channelId `6b11fdfa8541f09ecb394b84`
- 2026-12-06から YouTube は承認なしで自動公開（担当者了承済み）。公開前の自己チェックに通ったら create_post の schedulingType automatic・mode shareNow で公開し、get_post で公開URLを取る
- 2026-12-07から TikTok は Postiz から自動公開（担当者了承済み）。Postiz の TikTok「SEKAOKU」（tiktok-business、id `cmxblm0i8137kl407rfh17fbw`）に uploadFromUrlTool → integrationSchedulePostTool（type now、DIRECT_POST、brand_organic_toggle true、video_made_with_ai true、brand_content_toggle false、privacy_level PUBLIC_TO_EVERYONE）。UPLOAD は設定が捨てられるので使わない。TikTok Business の動画には非公開設定が効かない（テストでも公開になる）
- Postiz で公開できないときだけ、Buffer の TikTok「sekaoku」へ通知型で送り、担当者が「あなたのブランド」をオンにして手動投稿する
- 自己チェックに引っかかったときは両方とも下書き（saveToDraft）にして担当者に知らせる
- 下書きを後から公開するときは edit_post に mode shareNow と saveToDraft false の両方を付ける（付けないと下書きのまま残る）
- `experiments/log.csv` に1行追加して push する
