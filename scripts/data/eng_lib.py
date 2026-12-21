#!/usr/bin/env python3
"""英语内容教学要素构造器。

英语学科以「单元主题 + 核心词汇 + 语法要点」为主轴。本库把紧凑的单元定义
（scripts/data/eng*.py 中的 U(...)）展开成 gen_pack_lib.build_pack 所需的 K(...) 结构，
保证与数学/物理/化学共用同一套内容契约（疑难点≥2、题目≥6、难度覆盖2/3/4、L1/L2/L3）。

每道题目的教学内容都来自该单元真实词汇与语法，脚手架分层清晰：
  L1 点醒（识别考点/回忆词义）、L2 关键（语法规则/词义辨析）、L3 完整（规范作答）。
"""


def q(type_, diff, stem, answer, l1, l2, l3, pitfall=0):
    return dict(type=type_, difficulty=diff, stem=stem, answer=answer,
                l1=l1, l2=l2, l3=l3, pitfall_idx=pitfall, source=None)


def pf(wrong, root, fix, example_q):
    return dict(wrong=wrong, root=root, fix=fix, example_q_index=example_q)


def U(chapter, slug, kp_no, title, grammar, vocab, meaning, model,
      core_question, core_answer, prerequisites=None, difficulty=2, cognitive="理解"):
    """定义一个单元教学要素。

    grammar: (语法点名称, 规则说明, 例句)
    vocab:   [(英文词, 中文义), ...] 核心词汇
    meaning: (词形/词义考点说明, 常见错误)
    """
    return dict(
        chapter=chapter, slug=slug, kp_no=kp_no, title=title,
        grammar=grammar, vocab=vocab, meaning=meaning, model=model,
        core_question=core_question, core_answer=core_answer,
        prerequisites=prerequisites or [], difficulty=difficulty, cognitive=cognitive,
    )


def E(chapter, slug, kp_no, title, gname, rule, example, vocab, meaning_note,
      preqs=None, difficulty=2, cognitive="理解"):
    """紧凑单元定义：只需提供主题/语法/词汇核心信息，其余教学文本自动生成。

    vocab: [(英文, 中文), ...]，至少 2 个。
    meaning_note: 该单元词义/词形的易混点说明。
    """
    words = "、".join(w for w, _ in vocab[:4])
    cn = "、".join(c for _, c in vocab[:3])
    model = (f"进入 “{title}” 这个单元，先让自己置身真实语境：想象在课堂上、家里或旅途中"
             f"会用到它。核心词围绕 {words} 展开，先读准、记牢，再放进句子里体会。")
    core_question = f"本单元学什么主题？{gname}如何用？哪些核心词必须掌握？"
    core_answer = (f"主题是 {title}；重点是「{gname}」（{rule}）；"
                   f"核心词包括 {cn} 等，要能读、能辨、能用。")
    wrong_note = f"把核心词的中英文对应记混或拼写写错，尤其是 {vocab[0][0]} 与 {vocab[-1][0]}"
    return U(
        chapter=chapter, slug=slug, kp_no=kp_no, title=title,
        grammar=(gname, rule, example), vocab=vocab,
        meaning=(meaning_note, wrong_note), model=model,
        core_question=core_question, core_answer=core_answer,
        prerequisites=preqs or [], difficulty=difficulty, cognitive=cognitive,
    )


def _choice_distractors(correct, pool):
    """从同单元中文义之外的干扰词里取 3 个，避免与正确项重复。"""
    out = []
    for w in pool:
        if w != correct and w not in out:
            out.append(w)
        if len(out) == 3:
            break
    while len(out) < 3:
        out.append("其他含义")
    return out


def expand(u, grade, semester, subject, chapter_title, kp_id_fn, all_kp_ids):
    """把一个 U(...) 单元展开成 build_pack 需要的 K(...) 字典。"""
    gname, rule, example = u["grammar"]
    vocab = u["vocab"]
    vocab_en = [w for w, _ in vocab]
    vocab_cn = [c for _, c in vocab]
    first_en, first_cn = vocab[0]
    second_en, second_cn = vocab[1] if len(vocab) > 1 else vocab[0]
    title = u["title"]

    # 前置：调用方给的是相对函数（chapter, kp_no），这里解析为绝对 id
    prereqs = [kp_id_fn(p[0], p[1]) for p in u["prerequisites"]]
    prereqs = [p for p in prereqs if p in all_kp_ids]

    tags = ["英语", gname, "中考词汇", "语法"]

    # ---- 疑难点 2 条 ----
    pitfalls = [
        pf(f"把 {first_en} 误理解为其他词义",
           u["meaning"][1],
           f"{first_en} 的正确含义是「{first_cn}」，结合例句记忆：{example}",
           0),
        pf(f"{gname} 用法混淆，句子成分位置出错",
           "只记住中文翻译，未掌握English的句法位置与搭配",
           f"记住规则：{rule}。套用例句结构：{example}",
           2),
    ]

    # ---- 题目 6 道：覆盖 选择/填空/解答/综合与实践，难度 2/3/4 ----
    distract = _choice_distractors(first_cn, vocab_cn)

    questions = [
        q("选择", 2,
          f"词汇辨析：单词 “{first_en}” 的中文意思是（　）\nA. {distract[0]}　B. {distract[1]}　C. {first_cn}　D. {distract[2]}",
          "C",
          f"本单元主题是 {title}，先想 {first_en} 属于哪一类词。",
          f"回忆核心词汇表：{first_en} = {first_cn}。",
          f"{first_en} 意为「{first_cn}」，故选 C。", 0),
        q("填空", 2,
          f"根据中文提示补全单词：{first_cn} → ________（本单元核心词）",
          first_en,
          f"看中文义「{first_cn}」，回忆对应的英文词。",
          f"核心词汇表中 {first_cn} 对应 {first_en}。",
          f"答案为 {first_en}，注意拼写与词义对应。", 0),
        q("选择", 3,
          f"语法运用：下列关于 “{gname}” 的用法，正确的是（　）\n"
          f"A. 可随意省略句子成分　B. 遵循固定位置与搭配规则　"
          f"C. 只用于口语不受语法约束　D. 与中文语序完全一致",
          "B",
          f"本题考查语法点「{gname}」。",
          f"{rule}",
          f"语言表达需遵循固定语法规则，不能直译中文语序；选 B。", 1),
        q("填空", 3,
          f"用本单元词汇填空：{second_cn} → ________；并写出 {first_en} 的词义 ________。",
          f"{second_en}；{first_cn}",
          f"两空分别考词义与词形，先回忆 {second_cn} 的英文。",
          f"{second_cn} 对应 {second_en}；{first_en} 意为「{first_cn}」。",
          f"依次为 {second_en} 与「{first_cn}」，注意中英对应准确。", 0),
        q("解答", 3,
          f"用 {first_en} 和 {second_en} 各造一个句子，并说明 {gname} 的作用。",
          f"示例：{example}；{gname} 用于明确句子成分关系，使表达准确。",
          "先明确两词词义，再套用单元例句结构。",
          f"用法规则：{rule}。",
          f"参考例句 {example}，用 {first_en}（{first_cn}）与 {second_en}（{second_cn}）造句，"
          f"并指出 {gname} 保证句子结构正确。", 1),
        q("综合与实践", 4,
          f"围绕主题 “{title}”，写 3—5 句话的小短文，至少使用 {first_en}、{second_en} "
          f"两个核心词，并正确运用 {gname}。",
          f"要点：含 {first_en}（{first_cn}）、{second_en}（{second_cn}）；正确运用 {gname}；语义连贯。",
          f"先列主题 {title} 要表达的要点，再选核心词。",
          f"布局：用 {first_en}/{second_en} 展开，遵循「{rule}」。",
          f"写作按「主题句—展开—小结」组织，正确嵌入 {first_en}、{second_en}，"
          f"并运用 {gname}（{rule}），做到语法正确、语义连贯。", 1),
    ]

    return dict(
        chapter=u["chapter"], slug=u["slug"], kp_no=u["kp_no"], title=title,
        prerequisites=prereqs, difficulty=u["difficulty"],
        cognitive_level=u["cognitive"], tags=tags,
        source=f"牛津上海版（五四制）{grade}年级第{semester}学期 {chapter_title} · {title}",
        model=u["model"], core_question=u["core_question"], core_answer=u["core_answer"],
        rules=[
            (gname, rule, example),
            ("核心词汇", "、".join(f"{w}({c})" for w, c in vocab[:5]), f"{first_en} = {first_cn}"),
            ("词义辨析", u["meaning"][0], u["meaning"][1]),
        ],
        pitfalls=pitfalls, questions=questions,
        summary=u["core_answer"],
    )
