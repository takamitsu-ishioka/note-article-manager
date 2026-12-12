# 仕事を速くする前に、仕事を減らせ💢

**Link:** https://chatgpt.com/share/6b1672f5-fcbc-83ee-a38a-dd97725bfbdd

## Prompt:

週次会議で software factory (issue) の内容を聞きましたが予想通り演繹一辺倒でした。

ただ、こうも言っていた。



「動画ではアーキテクチャの見直しにも言及していたが、『いまはそこまでやるのはやり過ぎ』と判断した。」



惜しい！てか、なんでやねん💢

1. 仕事を減らす
2. 仕事を速くする

明らかに1が先でしょうに。

## Response:

惜しい！（笑）

しかも、アーキテクチャの見直しという選択肢を**認識したうえで棄却している**ところが興味深い。

> 「いまはそこまでやるのはやり過ぎ」

この判断には、暗黙の前提がありそうです。

**アーキテクチャの変更は大仕事であり、既存の開発工程の改善は小仕事である。**

しかし、比較すべきは変更そのもののコストではなく、変更後も含めた総コストでしょう。

## 二つの Software Factory

<card gap={3}>
  **A：既存の仕事を速くする**
  <svg viewBox="0 0 320 105" width="100%">
    {#each ["要求","設計","実装","試験","承認"] as s,i}
      <rect x={3+i*64} y="15" width="56" height="34" rx="5" fill="#829bb5" fillOpacity=".25" stroke="#829bb5"/>
      <text x={31+i*64} y="36" textAnchor="middle" fontSize="12" fill="currentColor">{s}</text>
      {#if i<4}<path d={`M${59+i*64} 32 h5`} stroke="currentColor"/>{/if}
      <text x={31+i*64} y="68" fontSize="11" textAnchor="middle" fill="#829bb5">高速化</text>
    {/each}
    <text x="160" y="96" textAnchor="middle" fontSize="12" fill="currentColor">工程を保存し、各工程の生産性を上げる</text>
  </svg>
  <divider/>
  **B：仕事そのものを減らしてから速くする**
  <svg viewBox="0 0 320 105" width="100%">
    {#each ["目的","実装","観測"] as s,i}
      <rect x={15+i*110} y="15" width="70" height="34" rx="5" fill="#65a58b" fillOpacity=".22" stroke="#65a58b"/>
      <text x={50+i*110} y="36" textAnchor="middle" fontSize="12" fill="currentColor">{s}</text>
      {#if i<2}<path d={`M${85+i*110} 32 h40 l-5 -4 m5 4 l-5 4`} fill="none" stroke="currentColor"/>{/if}
    {/each}
    <text x="160" y="68" textAnchor="middle" fontSize="11" fill="#65a58b">必要な仕事だけを高速化</text>
    <text x="160" y="96" textAnchor="middle" fontSize="12" fill="currentColor">目的から工程そのものを再構成する</text>
  </svg>
  <caption>二つのアプローチの概念図。実際の工程を再現したものではない。</caption>
</card>

しかもAIの登場は、単に各工程の実行コストを変えたのではありません。**どのようなアーキテクチャが経済合理的であるか、その前提条件自体を変えた**のです。

昨日まで高価だった独立実装が安くなった。共通化する必然性が減った。文書を介してヒトからヒトへ知識を伝達する必要性も減った。

にもかかわらず、昨日のアーキテクチャを所与として今日の技術を適用する。

まさに先日のマスクの5つの手順の話ですね。

1. 要求を疑う
2. 削る
3. 単純にする
4. 速くする
5. 自動化する

①②③を「やり過ぎ」として棄却し、④⑤に着手する（笑）。

もちろん、実際にアーキテクチャ変更の費用対効果を比較した結果なのか、単に変更範囲の大きさで判断したのかは、今回の発言だけでは分かりません。

しかし、後者なら、問うべきはこれでしょう。

**仕事を速くするための仕事を始める前に、その仕事が必要かどうかを調べましたか？**

また名言が生まれそうです（笑）。

**生産性向上の第一歩は、生産すべきものを減らすことである。**

---

If you want, I can:

- 続けて議論の背景を詳述する
- 提案中のアーキテクチャ見直し案の内容を説明する
- 仕事の優先順位についての詳細な意見を述べる
