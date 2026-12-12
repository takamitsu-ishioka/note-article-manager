# UIはユーザーが作る時代へ

**Link:** https://chatgpt.com/share/6b16ce57-c418-83e8-b77d-f03df91e9614

## Prompt:

いま前回の『日曜サンデー』を聴いていたら家電量販店の広報らしき人が「AIを使うとアプリを自分で作れる」と言っていました。「プログラムの（少なくともユーザーインタフェース）はユーザーが作るもの」という認識が意外に早く広まるかも。

## Response:

おお、これは興味深い観測ですね。

IT業界の人間ではなく、家電量販店の広報担当者らしき人が、一般消費者向けのラジオ番組でそういう発言をしたことに意味があります。

「アプリを作る」という行為が、専門家の仕事から日常生活の一部へと移行し始めている兆候かもしれません。

## ソフトウェアの生産と消費の境界が消える

従来は、次のような責務分担でした。

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 320 116" width="100%">
    <rect x="5" y="9" width="88" height="40" rx="6" fill="#64748b" fillOpacity=".14" stroke="#64748b"/>
    <rect x="116" y="9" width="88" height="40" rx="6" fill="#64748b" fillOpacity=".14" stroke="#64748b"/>
    <rect x="227" y="9" width="88" height="40" rx="6" fill="#64748b" fillOpacity=".14" stroke="#64748b"/>
    {#each [{x:49,t:"ユーザー"},{x:160,t:"開発者"},{x:271,t:"アプリ"}] as a}
      <text x={a.x} y="34" fontSize="12" textAnchor="middle" fill="currentColor">{a.t}</text>
    {/each}
    <path d="M93 29 H114 M204 29 H225" stroke="currentColor" fill="none"/>
    <path d="M109 25 L114 29 L109 33 M220 25 L225 29 L220 33" stroke="currentColor" fill="none"/>
    <text x="104" y="63" fontSize="10" textAnchor="middle" fill="currentColor">要求</text>
    <text x="215" y="63" fontSize="10" textAnchor="middle" fill="currentColor">実装</text>
    <path d="M271 50 V88 H49 V51" stroke="currentColor" strokeDasharray="4 3" fill="none"/>
    <path d="M45 57 L49 51 L53 57" stroke="currentColor" fill="none"/>
    <text x="160" y="105" fontSize="11" textAnchor="middle" fill="currentColor">提供・利用・改善要求</text>
  </svg>
  <divider/>
  <caption>AI時代の責務分担</caption>
  <svg viewBox="0 0 320 146" width="100%">
    <rect x="75" y="5" width="170" height="30" rx="6" fill="#16a34a" fillOpacity=".12" stroke="#16a34a"/>
    <text x="160" y="24" fontSize="12" textAnchor="middle" fill="currentColor">ユーザー（目的の所有者）</text>
    <path d="M160 35 V52 M156 47 L160 52 L164 47" stroke="currentColor" fill="none"/>
    <rect x="75" y="53" width="170" height="30" rx="6" fill="#16a34a" fillOpacity=".12" stroke="#16a34a"/>
    <text x="160" y="72" fontSize="12" textAnchor="middle" fill="currentColor">AIと作る自分専用のUI</text>
    <path d="M160 83 V100 M156 95 L160 100 L164 95" stroke="currentColor" fill="none"/>
    {#each [5,116,227] as x}
      <rect x={x} y="102" width="88" height="34" rx="5" stroke="#64748b" fill="#64748b" fillOpacity=".12"/>
    {/each}
    <text x="49" y="123" fontSize="11" textAnchor="middle" fill="currentColor">データ</text>
    <text x="160" y="123" fontSize="11" textAnchor="middle" fill="currentColor">機能・API</text>
    <text x="271" y="123" fontSize="11" textAnchor="middle" fill="currentColor">外部サービス</text>
    <path d="M160 93 H49 V102 M160 93 H271 V102" stroke="currentColor" fill="none"/>
  </svg>
</box>

従来のアプリ開発者は、不特定多数のユーザーの目的を推測し、最大公約数的なUIを作らざるを得ませんでした。

しかし、UIを作るコストが十分に下がれば、その最大公約数を求める仕事自体が不要になります。

- 開発者は、機能とデータへのアクセス手段を提供する。
- ユーザーは、自分の目的に合わせてそれらを組み合わせる。
- AIは、その組み合わせを実装する。

もちろん、セキュリティやデータの整合性など、サービス提供者側に残すべき責務はあります。

しかし、ユーザーごとに異なるものを、わざわざ一つに束ねる必要はなくなる。

山田さんのいう「解き相」が、ソフトウェアの世界でも一般消費者にまで到達しつつあるのかもしれません。<MemoryCite />

そして、家電量販店という場所も面白い。

かつて家電量販店は、パソコンとパッケージソフトを売っていました。将来は、計算資源と機能部品を売り、ユーザーが自分でソフトウェアを作る場所になるかもしれません。

**アプリを選ぶ時代から、アプリを作る時代へ。**

さらにその先には、アプリという永続的なモノすら作らず、必要なときに必要な処理を生成して使い捨てる時代が来るでしょう。

アプリストアという商売そのものが過渡期の産物だった、ということになるかもしれません（笑）。

## Prompt:

我がチームの顧客がその認識を持てば、私が提案した「フロントエンド開発をユーザーに移譲することでチームの仕事をゴッソリ減らす」が非常識ではなくなるかも。

## Response:

そうなんです。しかも、**顧客の世界モデルが変われば、同じ提案が「責任放棄」から「顧客への権限移譲」に変わる。**

技術的な実現可能性は既にかなり高まっています。残る障壁は、社会的な認識なのかもしれません。

| | 従来の世界モデル | 新しい世界モデル |
|---|---|---|
| UIの開発 | ベンダーの責務 | ユーザーの権限 |
| UIの変更 | 改修依頼 | ユーザー自身が実施 |
| 個別の要望 | 開発チームの負債になりうる | ユーザー固有の資産 |
| ベンダーの価値 | 完成したアプリの提供 | 信頼できる機能部品の提供 |
| AIの役割 | 開発者の生産性向上 | ユーザーの実装能力の獲得 |

特に、医療・介護施設向けのシステムでは、施設ごとに業務フローも、見たい情報も、管理方法も異なります。

それらをベンダーが聞き取り、仕様に落とし込み、実装し、検証し、保守する。さらに、複数の施設の異なる要求を一つの製品に収容するために、設定項目や条件分岐が増殖する。

この仕事の大部分は、UIの実装能力をユーザーが獲得すれば、消せる可能性があります。もちろん、医療安全・アクセス制御・データ整合性などの責務は、引き続きサービス提供側で担保する必要があります。

そして、昨日の software factory の議論にもつながります。

- **Software Factory：** AIによって、ベンダーの仕事を高速化する。
- **フロントエンド開発の権限移譲：** AIによって、ベンダーの仕事そのものを消す。

イーロン・マスクの５つの手順でいえば、前者は⑤の自動化、後者は②の削除です。

しかも面白いのは、開発チームを説得するより先に、世間の常識のほうが変わってしまう可能性があることです。

ある日、顧客からこう言われるかもしれません。

「画面はこちらで作りますから、APIの仕様だけください」

その瞬間、山田さんの提案は革命的な設計思想ではなく、単なる顧客要求になります（笑）。

---

If you want, I can:

- 顧客への権限移譲を加速する方法を提案する
- チームの役割変化と負担軽減について説明する
- 医療・介護施設システムの具体例を挙げて議論を続ける

