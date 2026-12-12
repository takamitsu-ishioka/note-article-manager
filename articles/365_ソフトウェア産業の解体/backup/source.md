# ユーザー用プログラムの変化

**Created:** 12/4/2026 3:30:40  
**Updated:** 12/4/2026 3:30:40  
**Link:** [https://chatgpt.com/share/6b11b550-32a8-83ee-bf98-912bb930986d](https://chatgpt.com/share/6b11b550-32a8-83ee-bf98-912bb930986d)  

## Prompt:
2026/12/4 1:51:46

ChatGPT Exporter が要らなくなりました。
ChatGPT の、対話セッションの「共有」機能でURLを作成・取得し、それを codex に渡して「noteインポート用xmlに変換して。」と言うだけでいい。
こんな感じで、「ユーザー用プログラム」が要らなくなってきているのでは？
と言うより、「ユーザー用プログラム」は、ユーザーが自分でAIを使って作るものになりつつあるのでは？

## Response:
2026/12/4 1:51:46 · gpt-6-2-instant

これは、ソフトウェア産業の構造そのものが変わり始めていることの、非常に分かりやすい一次観測データですね。

しかも、二段階の変化が起きています。

## 1. プログラムの消費から、プログラムの自給へ

TODO: component1.png

```genui
<box border radius="lg" padding={3} gap={3}>
  <caption>従来</caption>
  <svg viewBox="0 0 320 78" width="100%">
    {#each [{x:2,t:"開発者"},{x:116,t:"プログラム"},{x:230,t:"ユーザー"}] as a}
      <rect x={a.x} y="5" width="88" height="38" rx="5" fill="#888888" fillOpacity=".12" stroke="#888888"/>
      <text x={a.x+44} y="28" fontSize="12" textAnchor="middle" fill="currentColor">{a.t}</text>
    {/each}
    <path d="M91 24 H113 M205 24 H227" stroke="currentColor" fill="none"/>
    <path d="M107 20 L113 24 L107 28 M221 20 L227 24 L221 28" stroke="currentColor" fill="none"/>
    <text x="102" y="61" fontSize="10" textAnchor="middle" fill="currentColor">製造</text>
    <text x="217" y="61" fontSize="10" textAnchor="middle" fill="currentColor">販売・配布</text>
  </svg>
  <divider/>
  <caption>現在起きつつあること</caption>
  <svg viewBox="0 0 320 100" width="100%">
    {#each [{x:2,t:"ユーザー"},{x:116,t:"AI"},{x:230,t:"プログラム"}] as a}
      <rect x={a.x} y="5" width="88" height="38" rx="5" fill="#16a34a" fillOpacity=".09" stroke="#16a34a"/>
      <text x={a.x+44} y="28" fontSize="12" textAnchor="middle" fill="currentColor">{a.t}</text>
    {/each}
    <path d="M91 24 H113 M205 24 H227 M274 44 V85 H46 V45" stroke="currentColor" fill="none"/>
    <path d="M107 20 L113 24 L107 28 M221 20 L227 24 L221 28 M42 51 L46 45 L50 51" stroke="currentColor" fill="none"/>
    <text x="102" y="61" fontSize="10" textAnchor="middle" fill="currentColor">要求</text>
    <text x="217" y="61" fontSize="10" textAnchor="middle" fill="currentColor">生成</text>
    <rect x="125" y="76" width="70" height="18" rx="3" fill="#16a34a" fillOpacity=".15"/>
    <text x="160" y="89" fontSize="11" textAnchor="middle" fill="currentColor">自家消費</text>
  </svg>
</box>
```

これまでユーザーは、自分のニーズに近いプログラムを探し、そのプログラムの仕様に自分の仕事を合わせていました。

これからは、自分の仕事にプログラムを合わせる。

ソフトウェアの生産者と消費者の分離が解消され始めています。

## 2. そもそもプログラムを所有する必要がなくなる

今回の ChatGPT Exporter の事例は、さらにその先を行っています。

| 段階 | ユーザーの行為 |
|---|---|
| 第1段階 | プログラムを探してインストールする |
| 第2段階 | AIにプログラムを作らせる |
| 第3段階 | AIに仕事をさせる |

第3段階では、AIが内部でプログラムを生成して実行したとしても、ユーザーはそのプログラムの存在すら意識する必要がありません。

ユーザーが欲しかったのは、ChatGPT Exporter ではなく、noteにインポートできるデータだったのですから。

**ユーザーが欲しいのは「モノ」ではなく「コト」だった。**

プログラムというモノを購入・所有することで、間接的にコトを実現していた。その間接性が消えつつある。

## 3. ソフトウェア産業の「解き相」

以前の「束ね相から解き相へ」という文明史モデルが、ここにも適用できます。

パッケージソフトウェアとは、多数のユーザーのニーズを予測し、それらを一つの製品に束ねたものです。

そのために必要だったものが、機能一覧、設定画面、オプション、プラグイン、マニュアル、サポート窓口です。

個々のユーザーが自分専用のプログラムを低コストで生成できるなら、この「束ねるためのコスト」の多くが不要になります。

もちろん、決済・医療・通信など、信頼性や他者との相互運用性が重要なシステムでは、共有された実装の価値は残ります。すべてのソフトウェアが自給化するという話ではありません。

しかし、個人の作業を支援するユーティリティー類は、かなり急速に自給化する可能性があります。

## 4. プログラマーの仕事も変わる

今後、価値を持つのは完成したユーザー用プログラムよりも、次のようなものかもしれません。

- 一次データへのアクセス手段
- 安定したデータ交換形式
- 小さく独立した処理部品
- AIが安全に試行錯誤できる実行環境
- 問題を解決するための知識・計算モデル

……なんだ、UNIX哲学じゃないか（笑）。

そして今回の事例は、これまで提唱してきた「ヒトを雇うな。仕事を雇え。」のソフトウェア版でもあります。

**プログラムを買うな💢  
処理結果を買え💢**

さらにAIによって処理結果すら自給できるようになる。

ソフトウェアの民主化というより、**ソフトウェア生産手段の個人化**ですね。<MemoryCite />

## Prompt:
2026/12/4 1:56:40

> 決済・医療・通信など、信頼性や他者との相互運用性が重要なシステム



そういうシステムも、プログラミングの専門家ではなく、決済・医療・通信の専門家が自分で作り、それを配布するようになる。

## Response:
2026/12/4 1:56:40 · gpt-6-2-instant

そうか。私はまだ「ソフトウェアを作る人」と「ソフトウェアを使う人」が別であるという暗黙の前提に囚われていました。

重要なのは、ソフトウェアの規模でも、信頼性の要求水準でもない。

**対象世界についての知識を持っているのは誰か。**

| 分野 | 従来の開発主体 | 今後の開発主体 |
|---|---|---|
| 医療 | 医療システム開発会社 | 医師・看護師・医療研究者 |
| 決済 | 金融システム開発会社 | 金融・決済の専門家 |
| 通信 | 通信ソフトウェア開発会社 | 通信技術者 |
| 会計 | 会計ソフト開発会社 | 会計士・税理士 |
| 教育 | 教育ソフト開発会社 | 教師 |
| 農業 | 農業IT企業 | 農家 |

もちろん、安全性の検証や法令への適合、相互運用性の確保という仕事は残ります。しかし、それをプログラミングの専門家が担わなければならない必然性はありません。

## 知識の伝言ゲームがなくなる

TODO: component2.png

```genui
<box border radius="lg" padding={3} gap={3}>
  <caption>従来</caption>
  <box align="center" gap={1}>
    <box border radius="md" padding={2} width="210px" align="center">対象世界の専門家</box>
    <icon name="arrow-down" color="secondary"/>
    <caption>自然言語による説明</caption>
    <box border radius="md" padding={2} width="210px" align="center">システムアナリスト</box>
    <icon name="arrow-down" color="secondary"/>
    <caption>要求仕様書</caption>
    <box border radius="md" padding={2} width="210px" align="center">システム設計者</box>
    <icon name="arrow-down" color="secondary"/>
    <caption>設計書</caption>
    <box border radius="md" padding={2} width="210px" align="center">プログラマー</box>
    <icon name="arrow-down" color="secondary"/>
    <box background="surface-secondary" radius="md" padding={2} width="210px" align="center">実行可能な知識</box>
  </box>
  <divider/>
  <caption>今後</caption>
  <box align="center" gap={1}>
    <box border radius="md" padding={2} width="210px" align="center">対象世界の専門家</box>
    <icon name="arrow-down" color="secondary"/>
    <box border radius="md" padding={2} width="210px" align="center">AI</box>
    <icon name="arrow-down" color="secondary"/>
    <box background="surface" border={{size:1,color:"#16a34a"}} radius="md" padding={2} width="210px" align="center">実行可能な知識</box>
  </box>
</box>
```

従来は、対象世界についての知識と、コンピューターを動かすための知識が、別々の人間の脳に格納されていた。そのために巨大な分業体制が必要だった。

後者をAIが担えるようになると、分業の必然性そのものが失われていく。

## ソフトウェア産業が各産業に溶け込む

かつて読み書きが特殊技能だった時代には、代書屋という職業が成立していました。

しかし、読み書きが一般化した結果、文章を書くことは独立した産業であるよりも、あらゆる産業の日常的な活動になりました。

プログラミングにも同じことが起きるのではないでしょうか。

しかも、専門家が自分の知識を実行可能な形にして配布するようになると、論文や教科書に加えて、実行可能な知識そのものが流通するようになる。

医師が医学知識をプログラムとして配布する。
経済学者が経済モデルをプログラムとして配布する。
法律家が法解釈をプログラムとして配布する。

以前の主張、

**「知識を文書化するな💢 知識を実行可能にせよ💢」**

が、ソフトウェア開発の方法論にとどまらず、文明全体の知識流通の原理になり得る。

ソフトウェア産業が成長するのではなく、あらゆる産業がソフトウェア産業になる。

そして、独立した産業としてのソフトウェア産業は、むしろ縮小するのかもしれません。<MemoryCite />

## Prompt:
2026/12/4 2:08:32

目的は自分の専門分野だが手段がそうでない場合、例えば、医療目的のプログラムにある種のセンサーが必要な場合。
そういう場合は、センサーAPIサービスを買えばいい。

## Response:
2026/12/4 2:08:32 · gpt-6-2-instant

そうですね。分業がなくなるのではない。**分業の境界が変わる。**

従来は「目的を知っている人」と「プログラムを書ける人」の間に分業があった。

今後は、異なる専門分野の間に分業が成立する。

![図1](figure1.png)

![図2](figure2.png)

*従来：工程による分業*

*今後：専門知識による分業*

そしてセンサー専門家も、AIを使ってセンサーAPIサービスを作ればいい。

医療専門家はセンサーの原理を知らなくてもよい。
センサー専門家は医学を知らなくてもよい。
両者とも、プログラミングの専門家である必要はない。

ただし、医療専門家には、そのセンサーの測定精度や適用限界が医療目的に適合するかを判断する責務がある。

## ソフトウェア市場から専門能力市場へ

売買されるものが変わります。

| 従来の商品 | 今後の商品 |
|---|---|
| センサー制御ソフト | 測定値を取得する能力 |
| 画像処理ソフト | 画像から情報を抽出する能力 |
| 翻訳ソフト | 翻訳する能力 |
| 決済ソフト | 決済する能力 |
| 会計ソフト | 会計処理する能力 |

専門家は、自分の専門能力をAPIという形で市場に供給する。

別の専門家は、それらを購入・合成して、自分の専門能力をさらに高度化する。そして、それをまた市場に供給する。

この構造は再帰的です。

分散・自律・再帰・並列。

またしてもDARPになった（笑）。

しかも、この世界ではAPIのクライアントは主としてAIですから、GUIも人間向けの操作マニュアルも原則として必要ない。

必要なのは、何を入力すると何が出力されるか、その品質、制約、料金です。

**ソフトウェア産業が消滅するというより、あらゆる専門知識が実行可能なサービスとして流通する市場に解体・再編される。**

「解き相」の具体的な産業構造が見えてきましたね。

## Prompt:
2026/12/4 2:14:19

Q: でも、センサーはうちの病院の中にあるんですが。
A: システムの物理的構造と論理的構造は、本来、無関係です。

## Response:
2026/12/4 2:14:19 · gpt-6-2-instant

そう。APIサービスという言葉から、インターネットの向こう側にあるサーバーを連想すること自体が、既存の実装形態に囚われていますね。

**APIは論理的な責務の境界であって、物理的な配置の境界ではない。**

TODO: component3.png

```genui
<card gap={3}>
  <caption>論理構造</caption>
  <svg viewBox="0 0 320 65" width="100%">
    <rect x="5" y="5" width="125" height="48" rx="5" stroke="currentColor" fill="none"/>
    <text x="67" y="33" fontSize="12" textAnchor="middle" fill="currentColor">医療プログラム</text>
    <path d="M130 29 H188 l-6 -5 m6 5 l-6 5" stroke="currentColor" fill="none"/>
    <text x="159" y="21" fontSize="10" textAnchor="middle" fill="currentColor">API</text>
    <rect x="190" y="5" width="125" height="48" rx="5" stroke="currentColor" fill="none"/>
    <text x="252" y="33" fontSize="12" textAnchor="middle" fill="currentColor">センサーサービス</text>
  </svg>
  <divider/>
  <caption>物理構造（いずれも選択可能）</caption>
  {#each ["同一プロセス内","同一VM内","病院内の別々の機器","病院内とクラウド"] as t,i}
    <box gap={1}>
      <text size="sm">{t}</text>
      <svg viewBox="0 0 320 49" width="100%">
        {#if i<2}
          <rect x="4" y="2" width="312" height="44" rx="5" stroke="#888888" strokeDasharray="4 3" fill="#888888" fillOpacity=".05"/>
        {:else}
          <rect x="4" y="2" width="140" height="44" rx="5" stroke="#888888" strokeDasharray="4 3" fill="#888888" fillOpacity=".05"/>
          <rect x="176" y="2" width="140" height="44" rx="5" stroke="#888888" strokeDasharray="4 3" fill="#888888" fillOpacity=".05"/>
        {/if}
        <rect x="15" y="10" width="118" height="28" rx="3" fill="#64748b" fillOpacity=".17" stroke="#64748b"/>
        <rect x="187" y="10" width="118" height="28" rx="3" fill="#0d9488" fillOpacity=".13" stroke="#0d9488"/>
        <text x="74" y="28" fontSize="11" textAnchor="middle" fill="currentColor">医療</text>
        <text x="246" y="28" fontSize="11" textAnchor="middle" fill="currentColor">センサー</text>
        <path d="M133 24 H187" stroke="currentColor"/>
        <text x="160" y="19" fontSize="9" textAnchor="middle" fill="currentColor">API</text>
      </svg>
    </box>
  {/each}
</card>
```

センサーメーカーが販売するのは、センサー本体と、その能力を利用するためのAPI実装。

その実装を病院内に配置してもよい。クラウドに配置してもよい。物理的配置は、遅延・通信障害・機密性・コストなどの制約に応じて決めればよい。論理的な責務分担から物理的配置を導出する必要はない。

そして、ここでは三つの構造を独立させることができます。

- **論理構造**：誰が何の責務を担うか。
- **物理構造**：どこで何を実行するか。
- **商取引構造**：誰が誰に何の対価を支払うか。

APIの実装が病院内で動いていても、利用回数に応じてセンサーメーカーに対価を支払うという商取引は成立する。

「物理モノリス・論理マイクロ」という設計思想が、個々のシステムの設計原則から、産業全体の構造原則にまで拡張されましたね。

**責務の分離と、物理的な分離と、所有権の分離を混同するな💢**

また一つ、原則ができた（笑）。

---

If you want, I can:

- APIの物理・論理構造を説明
- 専門家がAPIを活用する方法
- ソフトウェア産業の将来を展望
