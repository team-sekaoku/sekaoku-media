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
- 「使わない言葉」（`kit/ng_words.md`）のNGワードは、ナレーション・字幕・画面の文字・絵文字・投稿文のどこにも入れない（TikTok・YouTube のガイドラインに触れるおそれがあるため。2026-12-07 担当者指示）。台本を書く段階でリストを見て避け、公開前に `python3 check_words.py PAGE.html 秒数 lines.json 投稿文.txt…` を必ず実行する。NGが出たら直して作り直し、NGなしになるまで公開しない。「注意」の言葉は条件を満たしているか確かめる。base の古い場面には 💸 や「秒やん」などNGを含むものがあるので、使うときは直す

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

### 毎日の作り方（2026-12-17 担当者決定。いちばん優先）
3日ローテーション（AB → 自由 → 豆知識）と訴求ABテストはやめる。**毎日、視聴者（グッズを持っている人）にとって価値のあるネタ**を1本作り、**見せ方のちがいだけ**を自己学習で試す。定期実行の指示文の「目的（訴求のABテスト）」「2. 今日の訴求を決める」「8. 記録する」の訴求ABの部分、この下の「3日ローテーション」「自己学習ループ」「訴求ABテスト」の節より、この節を優先する（下の節は記録として残すだけ。ただし表現のルールはそのまま守る）。
- 動画のルール・NGワード・言葉チェック・PR表示と注記・7:30公開・最後の「セカオク！」・素材の扱いは今までどおり。尺は15〜35秒
- セカオクは控えめに出す（上部タグ、最下部のPR表示・注記、最後の短いロゴ＋「セカオク！」）。「本日の注目商品」の日だけ、ウレAIの画面（kit/assets/s02_ureai.jpg など）を短く見せてよい

#### ネタ（毎日どちらか1つ）
1. **本日の注目商品（ウレAIのデータから）**：ウレAIのデータは Supabase にある（2026-12-17 担当者）。Supabase のコネクタ（ツール名に supabase を含むもの。なければ ToolSearch で探す）がこのセッションで使えるときはこちらを優先する
   - 使うのは読み取り（SELECT）だけ。テーブルの作成・変更・削除、データの書きかえ、マイグレーション、プロジェクトの設定変更は絶対にしない
   - 初めて使う回は list_projects → list_tables でウレAIの相場が入っているテーブルと列を探し、分かったこと（プロジェクト名、テーブル名、使う列、日付の列）をこの README の「ウレAIデータの場所」に書き足して push する。以降はそれを使う
   - 直近の相場データから、国内と海外の相場の差が大きい物・海外で探されている物などを1つ選んで「本日の注目商品」にする。選び方と使った行（商品名・日付・金額）を log.csv の notes に書く。同じ商品を7日以内に重ねない
   - ユーザーの個人情報（名前・メール・住所・出品者IDなど）が入った列は読まない・出さない。商品と相場の列だけを読む
   - コネクタが使えない日やデータが取れない日は、Google Drive（タイトルに「ウレAI」を含む直近7日のファイル）を見て、それもなければ 2. の越境豆知識にする
   - ウレAIデータの場所（2026-12-17 確認。読み取りのみ・SELECT だけ）：
     - **メイン：Supabase プロジェクト `sekaoku-v2`（id `chvcswaoptpyqzphwgjf`）＝本番アプリ**。`public.ranking_snapshots`（毎日 19:00 UTC ごろ更新）
       - `kind='trending_searches'` の `payload->'byLocale'`：アプリの表示言語ごと（en／ko／zh-Hans／zh-Hant／ja）の検索ワード上位10。例（12-16）：英語＝トヨタ MR2・ポケモン・ちいかわ・トミカ・Lorcana、繁体字＝遊戯王・ハンドタオル・トミカ。「海外の人がいまセカオクで探しているもの」として使える。前の日とくらべて新しく入ったワード・順位が上がったワードを優先して選ぶ
       - `kind='weekly_ranking'` の `payload->'productIds'` → `public.products`（name, price_jpy, view_count, status='active' のみ）：今週よく見られた出品。使うのは商品名（作品名＋種類にぼかす）と出品価格だけ。seller_id・出品者の名前・商品写真・説明文は使わない
       - 例のクエリ：`select payload->'byLocale' from ranking_snapshots where kind='trending_searches' order by computed_at desc limit 2`
     - 言い方：表示言語は国とは限らないので「英語で使っている人」「繁体字（台湾・香港など）で使っている人」と言う。人数・回数は少ないので数字は出さず「セカオクのアプリ内で検索されているワード（〇月〇日時点）」と書く。出品価格は「出品価格の例」と書き、相場・売れた値段とは言わない
     - **出品価格の例は「安い」と思われない値段にする（2026-12-20 担当者指示）**。その商品の出品の中で高めの例を選び、目安は **3,000円以上**。条件に合う出品がない日は金額を出さない（商品名だけ見せる）。800円（12-18 ハンドタオル）・1,480円（12-20 プロモカード）のような安く見える例は使わない
     - **参考：Supabase プロジェクト `sekaoku-core`（id `oaumvwfoqxxpflotztsz`）の `ure_ai_trending_keywords`・`ure_ai_country_rankings`** は 2026-06-16 の固定データ（更新されていない）、`ure_ai_market_knowledge` は0件。created_at が直近7日以内になるまで使わない
     - 個人情報が入るテーブル（users, seller_profiles, buyer_profiles, shipping_addresses, identity_verifications, auth.* など）、取引・お金のテーブル（transactions, stripe_*, payout_requests, seller_ledger_entries など）は読まない
   - 金額は「ウレAIの参考相場・表示例（〇月〇日時点）」と画面と投稿文の両方に書く。「この値段で売れる」「必ず高く売れる」とは言わない（「海外ではこのくらいの相場も」まで）
   - 商品名は作品名＋種類（例：〇〇のフィギュア）まで。キャラクターの絵・ロゴ・公式画像・商品写真は使わない（実在キャラクターは描かないルールのまま）。箱・カードの形・国旗などの記号で見せる。担当者が自分で撮った写真が素材フォルダにあり、使ってよいと書かれていればそれを使う
   - どこからもデータが取れない日は、ウレAIの数字を作らない（自分で金額を考えない）。その日は 2. の越境豆知識にする
2. **越境豆知識**：下の「3日目：豆知識」の中身（2026-12-17 変更の越境ネタ、裏付けのルール、言い方のルール）に従う。シリーズ名「海外で売れる？グッズ豆知識 #番号」は続ける

#### 見せ方の自己学習（ベースと挑戦を1日おきに）
- いまのベースの見せ方は `experiments/champion.md` の「いまのベース（毎日の作り方）」に書く。**最初のベースは「クイズ」**（これまでの3日後再生数でいちばん多い 1,246回）
- 1日おきに、ベースの日と挑戦の日を交互にする。log.csv の最後の行が「ベース」なら今日は「挑戦」、「挑戦」なら今日は「ベース」。2026-12-18 は「ベース」から始める
- 挑戦の日は、まだ試していない見せ方を優先する。候補：ランキング（ベスト3）／ニュース速報風／ささやき・秘密／実況／ビフォーアフター（日本ではこう→海外ではこう）／地図で旅する／よくある質問／1つの商品の物語／ドパガキ新型（テンポの速い叫び）／落ち着いた説明（12-11〜12-17の豆知識の型）
- 勝ちの決め方：挑戦の動画の3日後 total_views（YouTube＋TikTok）が、同じ時点で分かっているベースの動画の直近3本（なければあるだけ。0本なら、これまでのクイズ2本 12-10・12-16 を使う）の中央値の **1.3倍以上** で1勝。勝った見せ方は、次の挑戦の日に別のネタでもう一度作り（確認テスト）、2本続けて勝ったら「昇格」してベースを入れ替える。担当者の承認はいらない（入れ替えたら報告と PushNotification の先頭で知らせる）
- ネタの種類（注目商品／越境豆知識）でも再生数が変わるので、くらべるときは同じネタの種類どうしも見る（7本ごとの報告に並べる）
- 記録：log.csv の hook 列は「<ネタ>-<見せ方>」（例：越境豆知識-クイズ、注目商品-ランキング）。structure 列にネタの中身（テーマや商品）、other_change 列の先頭に「ベース」または「挑戦」と書く。出典URLやウレAIデータのファイル名は notes に書く
- views_3d.csv の type 列は「ベース」か「挑戦」、template 列は見せ方の名前にする
- 7本ごとの報告には、見せ方ごと・ネタごとの3日後再生数と、いまのベース、挑戦の結果（比）を表で入れる。3秒視聴率・完了率・CTRなどは取れない旨を書く

### 3日ローテーション（2026-12-09〜12-17。**2026-12-17 で終了**、上の「毎日の作り方」に置きかえ）
同じような動画が続いて飽きるため、3種類を順番に回す。定期実行の指示文の「2. 今日の訴求を決める」「8. 記録する」（hook 列の書き方）より、この節を優先する。
- 順番：AB → 自由 → 豆知識 → AB → …。今日の種類は、`experiments/log.csv` の最後の行の種類の「次」。種類は hook 列の頭で見分ける（「訴求名-A/B/C」＝AB、「自由-」＝自由、「豆知識-」＝豆知識）。2026-12-09（販売手数料無料-A）がABなので、2026-12-10 は「自由」から始める
- どの種類でも、動画のルール・NGワード・言葉チェック・PR表示と注記・7:30公開・最後の「セカオク！」は今までどおり

#### 1日目：AB（訴求ABテスト・ドパガキの新しい型）
- 訴求ABテストはこの日だけ作る。中身は下の「訴求ABテスト」に従う
- 見た目と声は、`experiments/champion.md` に書いてある「いまのベースの型」（最初は「ドパガキの新しい型」）で固定する（下の「自己学習ループ」で入れ替わることがある）。最初のAB回（2026-12-12 の予定）で `kit/engine/ab_template.html` を新しく作る。それ以降のAB回はこれをコピーして、訴求の文字・ナレーション・アプリ画面だけを差し替える。演出・色・BGM・尺の割り振り・カバーの位置は変えない
- 2026-12-08（高値販売-A）と 12-09（販売手数料無料-A）は旧型（明るい説明）なので、参考扱いにする。新しい型は「3 海外需要」から始め、11 まで行ったら「1 高値販売」「2 販売手数料無料」を新しい型で作り直す

#### 2日目：自由（ドパガキではない新しい型）
- 比べなくてよい実験の日。毎回ちがう見せ方を試す（log.csv の「自由-」の行を見て、まだやっていないものを選ぶ）
- 見せ方の候補：ささやき・秘密／実況／落ち着いた説明／クイズ（どっちが高い？）／ビフォーアフター／アプリ画面の操作だけで見せる／1つの商品の物語／よくある質問に答える
- ドパガキ（叫び続ける・フラッシュの連発）にはしない。訴求はどれでもよい（表現のルールはABと同じ）。尺は15〜35秒
- 最後の短いロゴ＋「セカオク！」は入れる（強く叫ばなくてよい）
- 記録：hook 列は「自由-<見せ方>」（例：自由-クイズ）。other_change に訴求名を書く

#### 3日目：豆知識（フォロワーを増やすことだけが目的）
- **2026-12-17 担当者指示で中身を変更**：フリマでよくある豆知識（梱包・写真・付属品など）はやめて、**越境（海外）ならではの豆知識**にする。「日本では価値が低い・ふつうの物でも、海外では価値が出ることがある」「日本と海外で人気がちがう」といった、海外独自のネタを視聴者に届ける（担当者の例：ポケモンなどは海外のほうが人気がある、など）
- 対象は自分のグッズを持っている人（推し活・コレクション整理）。シリーズ名は「海外で売れる？グッズ豆知識 #番号」のまま（番号は log.csv の豆知識の回数＋1。#1〜#3 は旧テーマ）
- セカオクはほぼ出さない。出すのは上部タグ、最下部のPR表示・注記（常時表示のルールはそのまま）、最後の1.5秒ほどの小さなロゴ＋短い「セカオク！」だけ。アプリ画面やセカオクの機能の説明は入れない
- テーマの候補（使ったものは log.csv で確かめて重ねない。下はあくまで候補で、作る日に WebSearch で裏付けが取れたものだけ使う）：
  - 日本と海外で人気の大きさがちがう作品・ジャンル（例：ポケモン、日本では昔の作品が海外では今人気、など）
  - 日本語版のグッズ・カードが、海外のコレクターに好まれることがある（日本語のパッケージや日本版ならではの仕様）
  - 日本でしか手に入らない物：一番くじなどのくじ景品、ゲームセンターのプライズ、コンビニ・カフェのコラボ品、イベント・地域限定品
  - 海外では発売・放送されなかった作品や、海外に入りにくい日本の雑誌・本の付録
  - 帯・特典・おまけ（日本では捨てがちな物）が、海外では「そろっている」ことの価値になることがある
  - 国や地域によって人気のジャンルがちがう（例：アメリカ・アジア・ヨーロッパの傾向）
- 裏付け：ネタは毎回、作る日に WebSearch（必要なら extended）で確かめ、信頼できる出典（報道・公式発表・業界の調査など）があるものだけ使う。使った出典のURLを log.csv の notes に書く。裏付けが取れないネタは使わない
- 言い方：「〇倍で売れる」「〇割高い」のような金額・数字や、「海外では必ず人気」「誰でも高く売れる」のような断定は出さない。出典に数字があっても、動画では「人気があると言われる」「探している人がいることも」「価値が出ることがある」まで。作品名は事実を話すために文字やナレーションで出してよいが、キャラクター・ロゴ・公式画像・商品写真は描かない・使わない（README の「実在キャラクター・他社ロゴは描かない」はそのまま）。絵は地球・国旗・箱・カードの形などの記号で見せる
- 「せどり」「仕入れ」「転売」の話はしない（仕入れ販売は保留中、「転売」はNGワード）
- トーンは落ち着いた、親しみやすい説明（ドパガキにしない）。尺は15〜30秒
- 投稿文：冒頭に豆知識の検索語（例：アニメグッズ 海外 人気、日本限定 グッズ 海外）を入れる。セカオクには「セカオク公式アカウントです」程度で触れるだけ。PR注記はいつもどおり入れる（販売手数料0円に触れないなら、振込手数料の注記はいらない）
- 記録：hook 列は「豆知識-<テーマ>」（例：豆知識-日本版が人気）。other_change の先頭に「越境ネタ」と書く（12-17までの旧テーマと分けて比べるため）

#### 素材（担当者が撮った映像）
- 担当者が Google Drive の「セカオク動画素材」フォルダに置く。ファイル名の頭には、撮影リストの番号（A1・B3 など）が付く。毎回 Drive の search_files で探し、あればダウンロードして、リポジトリの外（`/home/claude/work/footage`）で使う。撮ったままの素材はリポジトリ（公開）に置かない。Drive の共有設定は変えない
- 自由・豆知識の回で優先して使う。AB回は型を固定するので、素材を使うなら `ab_template.html` を作るときから入れる
- 顔・住所・送り状・他社ロゴ・実在キャラのグッズが映っていたら、ぼかすか、使わない
- 素材が初めて届いた回は、使えるかどうかと足りないものを報告に書く

#### 記録の追加
- 毎回、Postiz の integrationAnalyticsTool で YouTube（`cmxbln3mn1385l407j7h7yhkq`。数字を見るだけで、投稿は Buffer のまま）の7日分を取る。`experiments/channel_daily.csv` に日ごとの行を書く（同じ日付の行は上書き）。列は date, yt_subs_gained, yt_subs_lost, yt_avg_view_pct, yt_minutes_watched, tiktok_views_latest
  - TikTok（`cmxblm0i8137kl407rfh17fbw`）はフォロワー数が取れない（2026-12-09 確認）。Views の最新値を、取った日の tiktok_views_latest に書く
- 毎回（種類に関係なく）、3日前に公開した動画の再生数を `experiments/views_3d.csv` に書く。YouTube は list_posts（includeMetrics）、TikTok は postAnalyticsTool で取る。列は date_checked, video_date, type（AB/自由/豆知識）, hook, template（ABの型の名前。AB以外は見せ方の名前）, days_since, yt_views, tt_views, total_views, yt_likes, tt_likes。すべての動画を「公開から約3日後」の同じ条件で比べるため
  - 取れなかった日（前の日の制作が失敗したなど）は空けておく。YouTube の数字は最大1日ほど遅れるので、days_since に実際の日数を書く

#### 自己学習ループ（2026-12-09〜12-17。上の「見せ方の自己学習」に置きかえ）
2日目「自由」で試した見せ方が、いまのABのベースの型より良い成果を出したら、ABのベースをその見せ方に入れ替える。担当者の承認はいらない（入れ替えたら報告で知らせる）。
- いまのベースは `experiments/champion.md` に書く（型の名前、作った日、ファイル、入れ替えの履歴）
- 「勝ち」の決め方：自由の動画の3日後再生数（total_views＝YouTube＋TikTok）が、同じ時点で分かっている「いまのベースの型で作ったAB動画」直近3本（3本ないときはあるだけ。0本なら判定しない）の total_views の中央値の **1.3倍以上**
  - 1本だけの勝ちは、たまたまのことが多い。勝った見せ方は、次の自由の日にもう一度、別の訴求で作る（確認テスト）。2本続けて勝ったら「昇格」。確認テストで負けたら昇格しない（log.csv の notes に結果を書く）
  - 確認テスト中の自由の日は新しい見せ方を試さない。それ以外の自由の日は、まだ試していない見せ方を優先する。昇格しなかった見せ方は、あとでもう一度試してもよい
- 昇格したら：
  1. 次のAB回で、その見せ方で `kit/engine/ab_template.html` を作り直す（前の型は `kit/engine/ab_template_<型の名前>.html` として残す）。構成（0〜3秒＝訴求 → 3〜12秒＝根拠 → 12〜20秒＝セカオクなら → 20〜25秒＝ロゴ＋「セカオク！」）、尺、A/B/C の冒頭の違い、PR表示・注記のルールはそのまま。変わるのは見た目・トーン・演出・声の演技
  2. `experiments/champion.md` に新しいベースと、昇格の根拠（数字）を書く
  3. log.csv の AB の行の other_change を「ab=<型の名前>」にする
  4. その日の報告と PushNotification の先頭で「ABのベースを〇〇に入れ替えた」ことと理由を伝える
- 訴求のくらべ方：訴求ABテストの順位は、同じ型で作った動画どうしでくらべる。昇格の前の型で作り終えた訴求は、パターンAの11本が終わったあと、新しいベースの型で作り直す（12-08・12-09の旧型の2本と同じ扱い）。そのため、テストの期間は長くなってよい（担当者了承済み）
- 7本ごとの報告には「いまのベース」「自由で試した見せ方と、ベースとの比（total_views ÷ ベースの中央値）」の表を入れる
- 7本ごとの報告では、種類（AB／自由／豆知識）ごとの再生数と、YouTube の登録者の増減・平均視聴率（channel_daily.csv から）も並べる

### 訴求ABテスト（2026-12-07〜12-17。**2026-12-17 担当者決定で中止**。表現のルールは今後も守る）
計画の原文は `experiments/ab_plan.md`。上の hook/structure/tone などの組み合わせ探しより、こちらを優先する。
- 11訴求（計画の10訴求に、担当者の指示で「円安メリット」を追加）。1本につきメイン訴求は1つだけ。対象は国内の出品者
- 進め方（2026-12-09 担当者決定で短くした）：まず11訴求をパターンAで1本ずつ、順番に作る。終わったら `experiments/views_3d.csv` で同じ型のAB動画をくらべ、「公開約3日後の再生数（YouTube＋TikTok）」の上位3〜4訴求だけ、パターンBとCを作る。それ以外の訴求のB・Cは作らない
- 順番（優先順位どおり）：1 高値販売 / 2 販売手数料無料 / 3 海外需要 / 4 副業・収益化 / 5 意外な商品価値 / 6 国内外の価格差 / 7 ウレAI / 8 Wanted / 9 売れ残り商品の販売 / 10 海外販売の手軽さ / 11 円安メリット
  - その日の訴求が下の「保留」に当たるときは飛ばして次へ進み、保留が解けたら戻る
- 3パターンの違い＝冒頭3秒の見せ方だけを変える。A＝問いかけ（例「そのグッズ、海外で探されてるかも？」）/ B＝言い切り（例「日本だけで売るのはもったいない」）/ C＝結果・画面を先に見せる
- そろえるもの（新しい型のAB回すべてで共通）：
  - 尺は約25秒（23〜27秒）
  - 構成：0〜3秒＝メイン訴求（文字とナレーション）→ 3〜12秒＝根拠（アプリ画面・例）→ 12〜20秒＝セカオクならどうなるか → 20〜25秒＝ロゴ＋「セカオク！」
  - 声：Fenrir。トーンは「ドパガキの新しい型」（テンポが速く元気。ただし言葉ははっきり聞き取れるように）。2026-12-08・09の旧型は「明るくテンポのよい説明」
  - CTA：ロゴ＋「セカオク！」で固定。商品は1/7フィギュア（MIREI）を基本にする
- 表現のルール（計画の注記より）：
  - 価格差・収益の訴求の金額は、アプリ画面の表示例（国内5,000円／海外8,000円など）を「表示例」と明記して使う（担当者了承済み）
  - 機能の訴求は公開済みの機能だけ（ウレAI・海外相場・Wanted（探してますリクエスト）・自動翻訳・QR発送・日本語で出品・月額/出品/成約0円）
  - 「元手0円」は手持ちのグッズを出品する場合だけ、と分かるように言う
  - 「販売手数料0円」と言うときは、全部タダに聞こえる言い方をしない。売上の出金時に銀行振込手数料がかかるので、動画の中（その場面の小さな注記「※出金時の銀行振込手数料はかかります」）と投稿文の両方に書く。「売上から何も引かれない」「手取りそのまま」とは言わない
  - 円安メリットの日は、WebSearch でその日の円相場の動き（円安か）を確認してから作る。具体的な為替レートの数字は動画に出さない。言い方は「円安のときは、海外の人から見ると日本のグッズが買いやすくなる」のように一般論にとどめ、「円安だから必ず高く売れる」とは言わない。円高に振れていたら、その日は飛ばして次の訴求へ進む
  - 副業・お小遣い系も「稼げる」と言い切らない（「〜かも」「〜に変わるかも」まで）
- 保留：仕入れ販売（古物商の許可など確認が必要）。今回の訴求には入れない
- 記録：log.csv の hook 列に「訴求名-パターン」（例：海外需要-A）、other_change 列の先頭に「ab=新型」と書く（旧型の2本は「ab=1周目」）
- 7本ごとの報告では、訴求ごとに YouTube・TikTok の再生数などを並べる。3秒視聴率・完了率・CTR・ダウンロード単価・会員登録・初回出品は Buffer/Postiz から取れないので、取れない旨を書く

## 投稿まわり
- 完成動画は `videos/YYYY-MM-DD_short.mp4` に置き、main に push。公開URLは
  `https://raw.githubusercontent.com/team-sekaoku/sekaoku-media/main/videos/<ファイル名>`
- このリポジトリは公開。置いた動画はURLを知っていれば見られるので、承認前の素材を他に置かない
- Buffer 組織「My organization」、YouTube「SEKAOKU」channelId `6b11fe4e8541f09ecb395595`、TikTok「sekaoku」channelId `6b11fdfa8541f09ecb394b84`
- 2026-12-20 担当者が Buffer に購入者（海外）向けの YouTube「SEKAOKU Global」channelId `6b27a35201be4a856c850b0c`（https://www.youtube.com/channel/UCtbKNZvbCDZ-9S50ff9bclQ）を追加。毎日の英語ショートは下の「グローバル（英語）版」に従う
  - 2026-12-20 担当者指示で、購入者向けの説明動画（英語・16:9の通常動画・69.5秒）を投稿：`kit/engine/global_buyer_guide_en.html`（`VW=1920 VH=1080 python3 render.py …` で横に書き出す）、`videos/2026-12-20_global_buyer_guide_en_16x9.mp4`。内容の出典は https://sekaoku.com/ja/sell と https://sekaoku.com/ja/legal/guide。英語のナレーションでは「SEKAOKU」の読みが崩れやすいので、最後の叫びは日本語の「セカオク！」を使った
  - **購入者はアプリではなくWeb（sekaoku.com）で買う（2026-12-20 担当者）**。購入者向けの動画・投稿文では「アプリ」「ダウンロード」「iPhone/Android」と言わず、sekaoku.com に案内する。修正版は `videos/2026-12-20_global_buyer_guide_en_16x9_v2.mp4`（https://www.youtube.com/watch?v=rNvR6aePGHA）。最初の版（アプリと案内した https://www.youtube.com/watch?v=kJEA0PHWbK4）は担当者が YouTube Studio で削除か非公開にする
- 2026-12-06から YouTube は承認なしで自動公開（担当者了承済み）。公開前の自己チェックに通ったら create_post の schedulingType automatic・mode shareNow で公開し、get_post で公開URLを取る
- 2026-12-08から公開時刻は毎日 朝7:30（日本時間）に固定（担当者決定。テストの条件をそろえるため）。YouTube は create_post の mode customScheduled・dueAt `YYYY-MM-DDT07:30:00+09:00`、TikTok は Postiz の type schedule・date はその日本時間7:30をUTCにした時刻（前日22:30）。制作が7:25を過ぎたら予約せず、その場で公開（shareNow / type now）。予約したら send_later で同じセッションに7:40に戻り、公開できたかを確かめてから報告する
- 2026-12-07から TikTok は Postiz から自動公開（担当者了承済み）。Postiz の TikTok「SEKAOKU」（tiktok-business、id `cmxblm0i8137kl407rfh17fbw`）に uploadFromUrlTool → integrationSchedulePostTool（type schedule ※上の7:30ルール、DIRECT_POST、brand_organic_toggle true、video_made_with_ai true、brand_content_toggle false、privacy_level PUBLIC_TO_EVERYONE）。UPLOAD は設定が捨てられるので使わない。TikTok Business の動画には非公開設定が効かない（テストでも公開になる）
- **Instagram「sekaoku_japan」（2027-01-02 担当者が作成・Buffer に連携。Buffer channelId `6b3864e2ff36e1dda27f1bd8`、Instagram ビジネスアカウント）**：2027-01-03 から、日本語のショート（朝7:30の `videos/YYYY-MM-DD_short.mp4` と、夕方17:00の `videos/YYYY-MM-DD_evening_short.mp4`）を、YouTube・TikTok と同じ動画・同じ時刻で Instagram リールにも出す。担当者のOKは待たない
  - Buffer で、YouTube 用に upload_asset した同じ動画アセットIDを使う（取れないときだけ raw URL でもう一度 upload_asset）。create_post は channelId `6b3864e2ff36e1dda27f1bd8`、schedulingType automatic、mode customScheduled、dueAt は YouTube と同じ（朝 `YYYY-MM-DDT07:30:00+09:00`／夕方 `YYYY-MM-DDT17:00:00+09:00`）、metadata.instagram は type reel・shouldShareToFeed true・isAiGenerated true。assets の video.metadata.thumbnailOffset にカバーのミリ秒
  - キャプションは TikTok のキャプションをもとにする（冒頭に検索語、短く、ハッシュタグ3〜5個）。Instagram のキャプションのリンクは押せないので、案内は「アプリストアで『セカオク』と検索」（プロフィールのリンクが使えると確かめられた日だけ「プロフィールのリンクから」）。「※動画の価格・売上画面は表示例で、演出を含みます。販売や価格を保証するものではありません。セカオク公式のPR動画です。」「※ナレーションはAI音声です。」と、その日の金額・参考相場の注記を入れる。キャプションも check_words.py にかける
  - 作る前に list_channels で sekaoku_japan（service instagram）とIDを照合し、list_posts で同じ動画の投稿（予約中・公開済み）がないことを確かめる。予約後に get_post で status scheduled と dueAt、7:40／17:10 の確認で status sent と externalLink を確かめる。予約の時刻を過ぎていたら shareNow
  - 英語版（SEKAOKU Global）は sekaoku_japan には出さない（英語版の Instagram は別のアカウント @sekaokuglobal、channelId `6b3866c2ff36e1dda27f2c3e`。定期実行の指示文の「10.」に従う）
  - 記録：log.csv／log_evening.csv の notes に「Instagram sekaoku_japan: Buffer 投稿ID・状態・URL」を書く（列は増やさない）。Instagram だけ失敗しても YouTube・TikTok は止めず、報告と PushNotification の先頭でそれを伝える
  - 3日後の再生数は、取れれば Buffer の get_post（includeMetrics）で取り、notes に書く（views_3d.csv の total_views は今までどおり YouTube＋TikTok のままにして、前とくらべられるようにする）
- Postiz で公開できないときだけ、Buffer の TikTok「sekaoku」へ通知型で送り、担当者が「あなたのブランド」をオンにして手動投稿する
- 自己チェックに引っかかったときは両方とも下書き（saveToDraft）にして担当者に知らせる
- 下書きを後から公開するときは edit_post に mode shareNow と saveToDraft false の両方を付ける（付けないと下書きのまま残る）
- Buffer へは、まず upload_asset（organizationId と動画の raw URL）で動画をアップロードし、返ってきた id を create_post の assets の video.id に入れる（2026-12-09 担当者が Buffer を接続し直して使えるようになった）。upload_asset が失敗したときだけ、これまでどおり video に url を直接書く
- `experiments/log.csv` に1行追加して push する

## 夕方の投稿：ウレAI注目商品（2026-12-28〜、2026-12-27 担当者指示）
朝7:30の投稿（上の「毎日の作り方」）とは別に、**毎日17:00（日本時間）に日本語のショートをもう1本**、YouTube「SEKAOKU」（Buffer）と TikTok「SEKAOKU」（Postiz）に出す。英語版（SEKAOKU Global）は夕方は出さない。担当者のOKは待たない。動画のルール・NGワード・言葉チェック・PR表示と注記・最後の「セカオク！」・投稿まわりの設定は朝と同じ。

### ウレAIの今の仕様（2026-12-27 確認。アプリ 1.0.2＝iPhone 12-22〜・Android 12-24〜）
- 担当者のスクリーンショット（12-28 8:35）で確認した画面：
  - 「**海外で調べる人が増えている**」：作品ごとのカード（例：デート・ア・ライブ **1.7倍**、折れ線グラフ、理由「完結編の劇場公開日と特報映像が発表」、「4週つづけて」）と、その作品の商品1つ（例：figma 時崎狂三 ＋1,238円）。横にスワイプで6枚ほど
  - 「**利益が大きい順**」（「12月28日の価格」）：商品ごとに「＋○円」（例：レックウザV ＋78,478円、ルギアV ＋24,661円、METAL BUILD エヴァンゲリオン初号機 ＋18,894円）。上昇中の商品には↗のマーク
  - 商品の詳細：「日本で買う 89,653円（出品8件・売れた4件）→ 海外で売る 135,946円（出品9件・売れた1件）」、内訳（仕入れ・送料・手数料・利益）、「アメリカへEMSで送る計算です。仕入れの送料は含みません」、「日本の商品ページを開く」ボタン
  - ウレAIに出る件数は 1.0.1 の20件から 1.0.2 で33件に増えた（app_events の ureai_results_shown.result_count）
- データの場所（Supabase `sekaoku-v2`、SELECT だけ）：
  - `market.trend_rises`（theme_code, first_day, last_day, multiple＝○倍, weeks＝○週つづけて, countries, line, reason_ja, reason_url, hidden_at）＋ `market.trend_themes`（code, name_ja, name_en, category）。もとは Wikipedia の国ごとの閲覧数（`market.sources` の wikimedia）。hidden_at が入っているものは使わない
  - `market.trend_theme_items`（theme_code → item_id）でその作品の商品につながる
  - `market.price_points`（item_id, segment_code, market＝domestic/overseas, observed_on, window_days＝30, listing_count, sold_count, low/p25/median/p75/high/average_jpy）。もとは「AIのWeb検索（OpenAI）」で集めた出品・売れた例（`market.sources` の ai_search）。毎日更新
  - 商品名は `catalog.item_names`（locale ja、is_display true）、状態の区分は `catalog.price_segments`（未鑑定・PSA 10・新品・未開封・中古 など）
  - `market.observations`（よその出品ページのタイトル・URL）と `market.item_photos`（よそのサイトの写真）は**使わない**（他社の画像・ページのため）。`ureai.appraisals` は user_id が入るので**読まない**
  - アプリの「日本で買う／海外で売る」の金額は、price_points の中央値とは少しちがう（アプリの中で計算している）。動画では **price_points の中央値**を「参考相場」として使い、日付を書く。アプリの画面の数字と同じだとは言わない

### 夕方の見せ方（2026-12-27 担当者決定）
- ネタは毎日1つ：①「海外で調べる人が増えている」作品（trend_rises の last_day が新しく、multiple が大きいもの）か、②国内と海外の参考相場の差が大きい商品（price_points の最新日で、同じ item_id・segment の overseas の中央値 − domestic の中央値が大きいもの。listing_count が少なすぎるものはさける）。できれば①の作品に合う②の商品を組み合わせる
- 見せる数字：作品の「○倍」「○週つづけて」と理由（reason_ja があるときだけ。出典は reason_url を log の notes に書く）、商品の「国内の参考相場 ○円」「海外の参考相場 ○円」。差を見せるときは「海外の参考相場のほうが ○円高い例」まで
- **言わないこと**：「利益」「儲け」「仕入れ」「せどり」「転売」「日本で買って海外で売る」。アプリの画面にある言い方でも、動画・投稿文には入れない（仕入れ販売は保留のまま、NGワードのルールもそのまま）。対象は「家にある・持っているグッズ」として話す（例：「持っているなら、海外の相場も見てみて」）
- 「○倍」は「海外で調べる人の数（国ごと）が前より○倍」の意味。「売れる量が○倍」「値段が○倍」とは言わない。画面の注記は「海外で調べる人の数の伸び（○月○日まで）。売れる量・値段の倍率ではありません」とする
- **情報元の名前は出さない（2026-12-31 担当者指示）**：動画（ナレーション・字幕・画面の文字）と投稿文（タイトル・説明文・キャプション）に「Wikipedia」「ウィキペディア」「閲覧数」など、データの情報元が分かる言葉を入れない。言い方は「海外で調べる人が前の○倍」「海外で調べる人が増えている」まで。情報元（reason_url など）は log_evening.csv の notes にだけ書く
- 金額の注記：「ウレAIの参考相場（AIがWeb上の出品・売れた例から集めた直近30日の中央値・○月○日時点）。この値段で売れるとは限りません」
- 画像：キャラクター・公式画像・よその写真は使わない（今までどおり）。箱・カード・フィギュアの形などの記号で見せる。ウレAIの画面は kit/assets の古いスクリーンショットではなく、記号で作る（新しい画面の素材が担当者から届いたらそれを使う）
- 朝の動画と同じ商品・同じ作品を同じ日に使わない。夕方どうしで同じ商品は7日以内に重ねない
- 尺 15〜35秒、トーンは落ち着いた・テンポよい紹介（シリーズ名「今日のウレAI」）。最後に短いロゴ＋「セカオク！」
- ページ `kit/engine/evening_day_YYYY-MM-DD.html`、動画 `videos/YYYY-MM-DD_evening_short.mp4`、記録 `experiments/log_evening.csv`（列は log.csv と同じ。朝の log.csv には書かない＝朝のベース／挑戦の順番がずれないように）
- 公開：YouTube は Buffer で dueAt `YYYY-MM-DDT17:00:00+09:00`、TikTok は Postiz で date はその日の 08:00（UTC）。16:55を過ぎたらその場で公開。予約したら send_later で 17:10 に戻り、公開を確かめて報告する

## 改善のしかた（2026-12-28 担当者指示）
### 毎日の小さな改善（朝・夕方の作業で毎回。担当者のOKはいらない）
- 作り始める前に、直近の再生数（views_3d.csv、log_evening.csv の notes、channel_daily.csv の平均視聴率）と前の日の動画を見て、**小さな改善を1つだけ**決めて、その日の動画に入れる。例：フックの1コマ目の文字、最初の2秒のテンポ、字幕の大きさ・位置、カバーの秒数、タイトル・キャプションの冒頭の検索語、ハッシュタグ、ナレーションの速さ・演技の指定、BGMの音量、尺の数秒の調整
- 変えるのは1日1つ（何が効いたか分かるように）。朝の「見せ方の自己学習」（ベース／挑戦）の見せ方そのものは変えない
- やってはいけない小さな改善：NGワード・言葉チェック・PR表示と注記・表現のルール・公開時刻・投稿先・データの読み方（SELECTだけ・個人情報を読まない）を変えること。これらは改善の対象外
- 記録：`experiments/improvements.csv`（列 date, slot（morning／evening）, change, reason, video_file, result）に1行足す。result は3日後の再生数が出たら書く（前の同じ枠の直近3本の中央値とくらべて「上」「同じくらい」「下」と数字）
- その日の報告（SendUserMessage）に「今日の小さな改善：〇〇」を1行入れる

### 週1回の振り返り（毎週日曜の夜。別の定期実行）
- 1週間分（朝・夕方・英語版）の再生数・平均視聴率・登録者の増減・小さな改善の結果をまとめ、**方向性の改善案**を担当者に報告する
- 大きな変更（ネタの種類、シリーズ、投稿の回数や時刻、投稿先、見せ方のルール、表現のルール）は**提案だけ**して、担当者のOKが出てから README を変える。自分では変えない
- 1日2回投稿の影響（朝の動画1本あたりの3日後再生数・平均視聴率・登録者の増え方が、2回投稿の前より下がっていないか）を毎回確かめる
- 報告は `experiments/weekly/YYYY-MM-DD.md` にも残す

## グローバル（英語）版：購入者向けの毎日ショート（2026-12-21〜、2026-12-20 担当者指示）
日本語版とは別に、海外の購入者向けの英語ショートを毎日1本作り、YouTube「SEKAOKU Global」（Buffer channelId `6b27a35201be4a856c850b0c`）に投稿する。TikTok には出さない（担当者の指示があるまで）。日本語版の制作・公開が終わってから作る。担当者のOKは待たない。
- **ネタ：その日の「最新の動き」で、海外のファンが見たくなるもの**を、その日のデータから1つ選ぶ（担当者の例：本日の注目商品、新しく出品された商品、値下げされた商品、レア商品の紹介）。候補と選び方：
  1. **Just listed（新着）**：`products` の status='active' で published_at が直近24時間（なければ72時間）の出品。作品名・種類が海外で人気そうなもの、view_count が伸びているものを優先。1本で1〜3商品
  2. **Price drop（値下げ）**：毎回 `experiments/global_price_snapshot.csv`（列 date, product_id, price_jpy。active の全商品）を前の日の分とくらべ、price_jpy が下がった active の商品。値下げ前→後の金額を見せる。スナップショットは毎回上書きで push する（商品名は書かない）。前の日のスナップショットがない日はこのネタは使えない
  3. **Rare find（レア）**：名前に 限定・未開封・非売品・プロモ・初版・特典・受注生産・ポケモンセンター など入手しにくさを示す言葉がある active の出品、または高価格帯の出品。「レア」と言うのは、名前や説明に限定・非売品などと書いてある事実があるときだけ。「世界に1つ」などは言わない
  4. **Trending（検索トレンド）**：`ranking_snapshots` の trending_searches（英語・韓国語・中国語）で新しく入った・上がったワードと、それに合う出品
  5. **Wanted（探してます）**：`wanted_requests` の status が募集中で新しいもの（title と desired_price_jpy だけ使う。buyer_id・comment は使わない）
  - 前の日と同じ種類が続かないようにする。同じ商品は7日以内に重ねない。選んだ理由と使った行（商品名・日付・金額・product_id）を log の notes に書く
  - データの読み方は日本語版と同じ（Supabase `sekaoku-v2` の SELECT だけ。seller_id・出品者名・説明文の個人的な部分・購入者の情報は読まない・出さない）。使う列は products の id, name, price_jpy, status, published_at, view_count, condition, category_id と categories / category_translations の名前だけ
- **見せ方**：縦1080x1920・30fps・15〜35秒（必ず60秒未満）。英語のナレーション（Speko、Fenrir、language en）と英語の字幕。テンポよく「今日の更新」らしいニュース型（例：上部に「TODAY on SEKAOKU」「JUST LISTED」「PRICE DROP」「RARE FIND」のラベルと日付）。1コマ目から文字、空白コマなし
  - 商品名は英語にして（作品名＋種類、例：Demon Slayer Akaza figure）。「Listed price (example) as of Dec 21. Prices may change.」のように、出品価格であり変わることがあると画面と説明文に書く
  - **金額は米ドルを主にする（2026-12-22 担当者指示「円で言われても海外ではわからない。ドルとかにして」）**。画面は大きく「$182」、その下に小さく「(¥30,000)」。ナレーションも「one hundred eighty-two dollars」のようにドルだけで言う（円は言わない）。**「about」「approx.」などは金額に付けない（2026-12-22 担当者指示「aboutはいらない」）**。値下げは「$48 → $39」のように前と後をドルで見せる（下に小さく円）。説明文は「$182 (¥30,000)」の形
    - 換算レートは、その日に sekaoku.com のトップ（WebFetch）でドルと円が並んで出ている商品から計算する（2026-12-22 は「$9.06 ￥1,495」＝1ドル約165円。サイトにも「Prices may vary with exchange rates」と書いてある）。取れない日は WebSearch でその日の USD/JPY を調べる。使ったレートと出どころを `experiments/fx_usdjpy.csv`（date, jpy_per_usd, source）に書き、log_global の notes にも書く
    - ドルは整数に丸める（$10 未満だけ小数1桁まで）。目安であることは金額の横ではなく、下の注記だけで伝える。画面の常時表示の注記を「* USD prices are approximate (converted from JPY). Listed prices may change.」に、商品の場面の注記を「Listed price (example) as of Dec 22. USD at ¥165 = $1. Prices may change.」のようにする。説明文の注記にも「USD amounts are converted from JPY at ¥165 = $1 (as of 日付) and may differ from the price shown at checkout.」を入れる
    - 換算した金額で「cheap」「deal」などの言い方はしない（今までの断定しないルールのまま）
  - **出品の商品写真は使ってよい（2026-12-20 担当者）**。`product_images`（product_id, storage_path, sort_order）から sort_order の小さい写真を選び、公開バケット `product-images` の URL `https://chvcswaoptpyqzphwgjf.supabase.co/storage/v1/object/public/<storage_path の先頭の「product-images/」を除いた部分>`（取れなければ先頭を除かない形も試す）から取り、作業フォルダ（リポジトリの外、`/home/claude/work/`）に保存して使う。写真はリポジトリに置かない（完成動画の中に入るのはよい）。写真に顔・名前・住所・送り状などの個人情報が写っていたら、その写真は使わない。キャラクターを自分で描く・公式ロゴや公式画像を使うのは今までどおりしない
    - 2026-12-20 担当者が `chvcswaoptpyqzphwgjf.supabase.co` を許可済み。`…/object/public/product-images/<storage_path の「product-images/」より後ろ>` で HTTP 200 を確認（curl で作業フォルダに保存できる）。取れない日は写真なしで、箱・カード・フィギュアの形などの記号で見せ、報告の「気になる点」に書く
  - 断定しない：「guaranteed」「100%」「best price」「cheapest」「only one in the world」「selling fast」「last chance」などは言わない。在庫は1点ずつなので「Available now」ではなく「Listed now (while it lasts)」程度にする
  - 最後は sekaoku.com の表示（「Shop on sekaoku.com」）と、ロゴ＋日本語の「セカオク！」の叫び（英語の声だと名前の読みが崩れるため）。ナレーションで名前を言うときは「Seh-kah-oh-koo」と書いて合成し、transcribe（language en、keywords ["SEKAOKU","sekaoku.com"]）で確かめる
  - 購入者はWebで買う：「app」「download」「iPhone/Android」は言わない
  - 上部に SEKAOKU のタグ（「Web」）を常時表示。最下部に「[PR] Promotional video by SEKAOKU」「* Listed prices are examples and may change. Visuals are for illustration.」を常時表示
- **ページ**：`kit/engine/global_day_YYYY-MM-DD.html`（初回は `global_buyer_guide_en.html` の部品と日本語版の縦型エンジンを使って作り、2回目からは前の日のページをコピーして改造）。動画は `videos/YYYY-MM-DD_global_short.mp4`
- **投稿文（英語）**：タイトルは検索されそうな語を冒頭に、60字以内、末尾に「| SEKAOKU」（例：New Demon Slayer Figures Just Listed from Japan | SEKAOKU）。説明文に、取り上げた商品と出品価格（as of 日付、may change）、「Shop on the web: https://sekaoku.com」（商品ページのURLが確かめられたときだけ商品ページへのリンク。形が分からないときは https://sekaoku.com）、注記「* Listed prices are examples and may change. Sales and prices are not guaranteed. Official promotional video by SEKAOKU.」「* The narration is an AI-generated voice.」、ハッシュタグ3〜5個（#anime #animefigures #japan #SEKAOKU など）
- **チェック**：`check_words.py` を英語版のページ・lines.json・投稿文にもかけて「NGなし」。それとは別に、上の英語の断定語が入っていないか自分で確かめる
- **公開**：Buffer で create_post（channelId `6b27a35201be4a856c850b0c`、schedulingType automatic、metadata.youtube は type short、title、categoryId 26、privacy public、madeForKids false、isAiGenerated true）。公開時刻は日本語版と同じ日本時間7:30（2026-12-20 担当者「一旦同じでよい」。mode customScheduled、dueAt `YYYY-MM-DDT07:30:00+09:00`）。7:25を過ぎたら shareNow。7:40の確認で日本語版といっしょに status sent と externalLink を確かめ、エラーならやり直す（2〜3回まで）。チャンネルが別なので、日本語版の「1日の投稿上限」とは別に数えられる
- **記録**：`experiments/log_global.csv`（列 date, video_file, duration_s, topic_type, products, youtube_post_id, youtube_url, status, notes）に1行追加して push。3日後の再生数は Buffer の get_post（includeMetrics）で取り、notes に書く
- **報告**：7:40の報告（SendUserMessage と PushNotification）に、英語版のネタ・URL・タイトルも1〜2行で入れる。英語版だけ失敗したときも、その内容を先頭に書く
