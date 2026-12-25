# 「suspended って何？」 ― 素朴な疑問が、22 分で製品の機能になるまで

**Ctrl+Z の段差に、説明を付ける（2026-12-25 の AI との会話、AS IS）**

編集：Claude Code
校閲：山田喜三郎

Claude Code を使っていて Ctrl+Z を押すと、「Claude Code is suspended.」と出て、画面から AI が消えます。このページは、作者の「UNIX を使い慣れていない人は "suspended って何？" となるのでは？」という一言から、その答えが JibunDev の機能になって作者の手元で動くまでの、22 分の会話そのままです。作者は、コードを 1 行も書いていません。

登場する AI は 2 人です。**Claude Code** は JibunDev を作る側、**JibunDev の Claude Code** は、作者の PC に入った JibunDev の中で、使う人を手伝う側です。

読むときの目印に、流れが変わった所を挙げます。

- **09:14:43** 「Ctrl+ZはUNIX理解のきっかけになるので残しましょう」 段差を無くすという AI の推奨を採らず、段差に説明を付ける
- **09:20:56** AI が場所を書かずに「`make build` を流して」と案内し、作者が言われたとおりに打って止まる
- **09:21:50** 「JibunDev のログを読んでください」 何が起きたかを説明する代わりに、記録を読ませる
- **09:29:05** 「説明が昔のままです」 AI がまた、案内を 1 つ落としていた
- **09:33:43** JibunDev が、自分の何が新しくなったかを、自分で説明する

AI の間違いも、そのまま残しています。作る側の AI が案内で落としたことは 2 つとも、JibunDev の側の直しになりました。

- 前の回（同じ朝の、この会話の前半）: https://note.com/kisaburo_y/n/n1da899d898fc
- JibunDev: https://jibundev.starship.jp/
- コード: https://github.com/takamitsu-ishioka/jibundev
- JibunDev・PLATON・Ghost の説明: https://takamitsu-ishioka.github.io/systems/

> **編集について**
>
> 2 つの会話の記録（JibunDev を作る側と、JibunDev の中）を、時刻の順に 1 本に並べています。発言は元のままで、上の説明と目印のほかに、要約・編集・解説はしていません。発言の後ろの時刻は、その発言の時刻（JST）です。AI が実行したコマンドとその出力、考えている途中の文は入っていません。「!」で始まる行は、作者が Claude Code の中から打ったコマンドです。伏せた所はありません。

**山田喜三郎**（09:12:55）

Claude Code is suspended.

UNIX (Linux) を使い慣れていない人は "suspended って何？" となるのでは？

**Claude Code**（09:13:04）

なると思います。しかも、段差は 3 つ重なっています。

1. **言葉**: 「suspended」は英語で、「停止処分」のようにも読めます。壊れたか、怒られたと思う人もいそうです。
2. **きっかけ**: たいていは Ctrl+Z です。Windows では「元に戻す」なので、書き間違いを直そうとしただけで、画面から Claude が消えます。
3. **戻り方**: `fg` と打てば戻りますが、UNIX を知らなければ思いつきません。会話は消えていないのに、消えたと思って窓を閉じてしまいそうです。

今日の言葉で言えば、「次にすることが見えないと、そこで止まる」の実例です。初めての人には、こう出るべきです。

> Claude は休んでいます。会話は残っています。
> 戻るには、`fg` と打って Enter を押してください。

この文は Claude Code のものなので、私たちには直せません。でも、**JibunDev の利用者には、JibunDev の側で手当てできるかもしれません。** 考えられるのは次の 3 つです（どれも、できるかはまだ調べていません）。

a. Ctrl+Z を押しても休まないようにする（段差そのものを無くす。おすすめ）
b. 休んだら、上のような日本語の案内を出す
c. 最初の案内に「消えたら `fg`」と書いておく（読まれない気がします）
d. どれでもない

a ができるか、調べてみましょうか？　いま書き留めるだけにして、後日でも構いません。

**山田喜三郎**（09:14:43）

Ctrl+ZはUNIX理解のきっかけになるので残しましょう。
で、その場で「今何が起きたのか」を説明する。英語でいいです。

**Claude Code**（09:14:47）

いいですね。段差を消さずに、段差に説明を付ける。では、JibunDev で Claude Code がどう起動されるかを見ます。

**Claude Code**（09:16:28）

できました。本物の Claude Code を起動して Ctrl+Z を押すと、こう出ます。

```
Claude Code is suspended. Run `fg` to bring it back · ctrl+_ to undo typing
[1]+  Stopped                 claude

What just happened?
  You pressed Ctrl+Z. On Linux it does not mean "undo". It means "pause this program and give me the terminal".
  Claude Code is paused, not closed and not broken. Your conversation is still there.
Next: type  fg  and press Enter to go back to it. (fg = foreground)
```

上の 2 行は Claude Code と Linux の文、その下が JibunDev の説明です。

- **Ctrl+Z の働きは変えていません。** Claude Code に限らず、どのプログラムを止めても出ます。UNIX を知るきっかけになります。
- 出るのは止めた直後の 1 回だけです。空の Enter では繰り返しません。
- 本物の端末の動きで確かめる検査を 7 つ作り、全部通りました。JibunDev を組み立て直す `make build` そのものは、まだ流していません。
- 今日の決定と捨てた案は、`docs/decisions.md` に残しました。

すでに JibunDev を入れている人には、`make build` をもう一度流すと効きます。

この変更（6 ファイル）を jibundev リポジトリ（公開）に commit・push してよいですか？

**山田喜三郎**（09:16:54）

はい、commit・push してください。

**Claude Code**（09:17:08）

jibundev に push しました（`b69937a`、6 ファイル）。

次にすることは 1 つです。急ぎません。**JibunDev の端末で `make build` を流してください。** そのあと新しいタブを開き、Claude Code で Ctrl+Z を押すと、説明が出るはずです。`make build` だけは、まだ誰も流していないので、これが最後の確認になります。

考えごとの続きも、いつでもどうぞ。

**山田喜三郎 → JibunDev**（09:20:56）

```
! make build
make: *** No rule to make target 'build'.  Stop.
```

**JibunDev の Claude Code**（09:21:11）

`make build` isn't needed. The tools it would build are already there.

- The error came from running `make build` in your home folder (`/home/jibun`), which has no build instructions. That's all it means.
- The tools for showing the constitution on screen are already in `~/llint/bin` (114 files, including the review and view tools). The setup only says to run `make build` when that folder is missing, so you can skip it.

What do you want to do with the constitution: just look at it, change a line, or approve changes?

**山田喜三郎**（09:21:50）

JibunDev のログを読んでください。

**Claude Code**（09:21:54）

JibunDev は別の環境（WSL）なので、そちらに残っている記録を探します。読むだけです。

**Claude Code**（09:21:59）

9:19〜9:21 の会話が 2 つあります。両方を読みます。

**Claude Code**（09:22:14）

原因が分かりました。あと 1 つ、JibunDev を更新する正しい入口を確かめます。

**Claude Code**（09:22:21）

読みました。**私の案内が悪かったです。すみません。**

**起きたこと**（JibunDev、9:20）
1. `make build` をホームで打ち、「No rule to make target 'build'」で止まりました。
2. 私が、**どこで打つかを書かなかった**からです。しかも JibunDev の中身はまだ古い版なので、場所が合っていても今日の変更は入りませんでした。
3. JibunDev の Claude は「`make build` は不要です。道具はもうあります」と答えました。今日の変更を知らないので、もっともらしく間違えています。

昨日のあなたの言葉どおりです。「ステートマシンの操作法は、ステートを確認してから指示すべし」。私は JibunDev の状態を見ずに指示しました。

**次にすることは 1 つです。JibunDev の新しいタブを開いて、次の 1 行を打ってください。** Claude の中ではなく、端末に直接です。

```
jibundev_update.sh ~/jibundev
```

どのフォルダーで打っても動き、最新版の取り込みから組み立てまでを続けて行います。終わったら「できた」と教えてください。

同じ落とし穴は、JibunDev 自身の案内にもあります。検査に落ちたときの「Next: make build」も、場所を書いていません。どこで打っても通る `make -C ~/jibundev build` のような形に直したいので、更新が済んだら相談させてください。

**山田喜三郎 → JibunDev**（09:24:41）

おはようございます。今回のバージョンアップの内容を簡潔に説明してください。

**JibunDev の Claude Code**（09:24:53）

おはようございます。今回の更新で変わったのは主に次の 3 つです。どこからを「今回」とするかは確かめていないので、変更の履歴から 12/23〜12/25 の分をまとめました。

**1. 憲法に 2 行増えました（三「易しく伝えよ」）**
- AI は、うまくいってもいかなくても、あなたが次にすることを 1 つだけ示します。することが無ければ「無い」と言います。
- AI は、オン／オフのように今の状態で操作の意味が変わるものの使い方を教える前に、いまどの状態かを先に確かめます。
  - 例: バンドがもう心拍を送っているのに「送信を始めるには押す」と案内すると、言われたとおり押した人は送信を止めてしまいます。

**2. 会話の記録が自動で残るようになりました**
- 会話を閉じるときと、長い会話を要約して詰め直す直前に、記録が保存されます。閉じるときは、保存中であることと結果が画面に出ます。
- AI が自動で差し込んだ文は、あなたの発言として記録されなくなりました。
- 会話を ID で探すときの保存が、約 30 秒から 1 秒未満に速くなりました。

**3. 細かい改善**
- Ctrl+Z でプログラムが止まったとき、何が起きたかと戻り方をその場で説明するようになりました。
- 案内のページに「自分で作れる気がしない人は、どうしたいかを教えてください。見積もりは無料」が足されました。

あなたが次にすることは、特にありません。

**山田喜三郎**（09:26:34）

JibunDev のログを読んでください。
エクセレントォォォォォ！！！！！（笑）

**Claude Code**（09:26:36）

うまくいったようですね（笑）。何が起きたか、読みます。

**Claude Code**（09:26:50）

念のため、増えた 2 行が、JibunDev にいる「あなたの憲法」（`_mine`）のほうにも入ったかを確かめます。

**Claude Code**（09:26:57）

エクセレントですね（笑）。JibunDev が、自分の新しくなった所を自分で説明しています。

**記録で確かめたこと**
- 9:23 に最新版（`b69937a`）になり、検査は全部 ok です。Ctrl+Z の説明も入っています。
- 9:24 の「バージョンアップの内容を簡潔に説明してください」に、12 秒で 3 点にまとめて答えています。
- 「ステートマシン」という言葉を使わず、「バンドがもう心拍を送っているのに『押す』と案内すると、止めてしまう」と、昨夜の実例で言い換えています。
- 最後の一文は「**あなたが次にすることは、特にありません。**」です。昨夜足したばかりの規則を説明しながら、その規則どおりに終わっています。
- 規則は、あなた用の憲法にも食い違いなく入っていました。あなたが直した憲法は残したまま、です。

今朝の「suspended って何？」という一言が、その日の朝のうちに、製品の機能になって手元に届いたことになります。

一つだけ正直に言うと、「今回」がどこからかは、JibunDev には分かっていませんでした（本人もそう断っています）。実際の前の版は 12-19 で、答えは 12-23 以降だけです。更新したときに「前の版から変わった所」を渡せば直せます。

さきほどの「Next: make build」に場所が無い件と合わせて、直す候補が 2 つです。

a. 2 つとも直す（手元で直して検査し、公開の前に聞きます）
b. 書き留めるだけにして、考えごとに戻る
c. どれでもない

**山田喜三郎**（09:28:04）

2つとも直してください
その後、これもnote化しましょう。

**Claude Code**（09:28:12）

了解です。2 つ目は、保存する物を増やさずに済むかも含めて、今の作りを見ます。

**山田喜三郎**（09:29:05）

JibunDev で Ctrl+Z をしても説明が昔のままです。

**Claude Code**（09:29:23）

状態を先に確かめます。端末がいつ開かれたものかと、JibunDev の本物の設定で説明が出るかの両方を見ます。

**Claude Code**（09:30:31）

**Ctrl+Z は直っています。端末のほうが、更新の前のままでした。** 端末は開いたときの設定を持ち続けます。あなたのタブは 9:18 に開いたもので、更新は 9:23 です。JibunDev で新しい端末を開いて試すと、説明が出ました。

また私が、案内で「新しいタブを開く」を落としました。そこで、頼まれた 2 つと一緒に、3 つ直しました。

1. **「Next: make build」に場所を付けた**: `make -C ~/jibundev build` のように、どこで打っても通る形にしました。
2. **「今回」の範囲を Claude が知っている**: 会話の始めに「前の版から今の版へ、変更 n 件」が Claude に伝わります。git がもう覚えている情報を読むだけで、保存する物は増やしていません。
3. **更新の最後の案内**: 「新しい JibunDev のタブを開いて、そこで始める」にしました。

検査は 7 種類、114 項目すべて通りました。`make build` での組み込みは、JibunDev ではまだ試していません。

この変更（7 ファイル）を jibundev リポジトリ（公開）に commit・push してよいですか？

a. commit・push する（そのあと更新を 1 回だけ流してもらい、note の記事に進みます）
b. まだしない
c. どれでもない

**山田喜三郎**（09:31:18）

A

**Claude Code**（09:31:33）

push しました（jibundev の `6a731ff`、7 ファイル）。

次にすることは 1 つです。**JibunDev の端末（Claude の中ではなく）で、次の 1 行を打ってください。**

```
jibundev_update.sh ~/jibundev
```

いま Claude Code が動いているタブなら、新しい JibunDev のタブを開いて、そこで打ってください。最後に「all ok. Next: open a new JibunDev tab …」と出れば成功です。

出たら「できた」と教えてください。続けて、そこで Ctrl+Z と「今回のバージョンアップの内容は？」を試してもらいます。その結果までを、記事の結びにするのがよいと思います。

**山田喜三郎 → JibunDev**（09:33:32）

今回の更新の内容は？

**JibunDev の Claude Code**（09:33:43）

今回の更新は、**次に何をすればいいかの案内を分かりやすくした**ものです（2026-12-25、変更 1 件）。

TODO: table1.png

いま私が答えられたのも、3 つ目の変更のおかげです。

次にすること：まだなら、新しい JibunDev のタブを開いて、そこで作業を始めてください。

**山田喜三郎**（09:35:02）

完璧！
```
jibun@KISABURO:~/work$ claude_launch.sh today

Claude Code is suspended. Run `fg` to bring it back · ctrl+_ to undo typing

[1]+  Stopped                 claude_launch.sh today

What just happened?
  You pressed Ctrl+Z. On Linux it does not mean "undo". It means "pause this program and give me the terminal".
  Claude Code is paused, not closed and not broken. Your conversation is still there.
Next: type  fg  and press Enter to go back to it. (fg = foreground)
```

---

「自分では作れる気がしない」という方も、どうしたいかを教えてください。見積もりは無料です。連絡先は https://jibundev.starship.jp/ にあります。

#AI #ClaudeCode #Linux #UNIX #UIデザイン #個人開発 #JibunDev
