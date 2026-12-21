"use client";

import { useState } from "react";
import type { Pitfall, Question } from "@/lib/types";

/**
 * 静态题目卡片：题干 + 三级脚手架 + 答案。
 * 不记录作答、不更新掌握度；只保留“先想 → 逐级提示 → 揭晓”的阅读顺序。
 */
export default function ScaffoldQuestion({
  question,
  pitfalls,
}: {
  question: Question;
  pitfalls?: Pitfall[];
}) {
  const [revealed, setRevealed] = useState(false);
  const relatedPitfalls = pitfalls?.filter((p) => question.pitfall_ids.includes(p.id)) ?? [];
  const hints = question.scaffold_hints;

  return (
    <div className="question-card">
      <div className="q-head">
        <span className="badge">{question.type}</span>
        <span className="badge diff">难度 {question.difficulty}</span>
      </div>

      <p className="stem">{question.stem}</p>

      {hints.length > 0 && (
        <details className="scaffold-ladder">
          <summary style={{ cursor: "pointer", fontSize: 13.5, color: "var(--brand)" }}>
            看三级脚手架（L1 → L2 → L3）
          </summary>
          <div className="mt8">
            {hints.map((hint, i) => {
              const level = `L${i + 1}`;
              const body = hint.replace(/^L\d+\s*/, "");
              return (
                <details className="scaffold-level" data-level={level} key={level}>
                  <summary>{level} · {i === 0 ? "点醒" : i === 1 ? "关键步骤" : "完整思路"}</summary>
                  <div className="level-body">{body}</div>
                </details>
              );
            })}
          </div>
        </details>
      )}

      <div style={{ display: "flex", gap: 8, alignItems: "center", flexWrap: "wrap", marginTop: 14 }}>
        <button className="btn" onClick={() => setRevealed((v) => !v)}>
          {revealed ? "隐藏答案" : "看答案"}
        </button>
      </div>
      <div className={`answer-box ${revealed ? "" : "hidden-answer"}`}>
        答案：{question.answer}
      </div>

      {relatedPitfalls.length > 0 && (
        <div style={{ marginTop: 12 }}>
          <div className="small muted">关联疑难点：</div>
          {relatedPitfalls.map((p) => (
            <div key={p.id} className="small faint" style={{ marginTop: 4 }}>
              <strong>{p.wrong_pattern}</strong> → {p.fix_strategy}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
