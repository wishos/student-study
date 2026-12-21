import Link from "next/link";
import { DEFAULT_MAP_HREF, semestersOf, subjectLabel } from "@/lib/href";
import type { KnowledgePoint, Question } from "@/lib/types";

type SubjectData = { kps: KnowledgePoint[]; questions: Question[] };

/** 首页：全学科静态内容概览，不读取任何掌握度或答题状态。 */
export default function HomeDashboard({
  subjects,
  perSubject,
}: {
  subjects: string[];
  perSubject: Record<string, SubjectData>;
}) {
  const allKps = subjects.flatMap((s) => perSubject[s]?.kps ?? []);
  const allQuestions = subjects.flatMap((s) => perSubject[s]?.questions ?? []);
  const realKps = allKps.filter((k) => k.status !== "stub");
  const typeCount = new Set(allQuestions.map((q) => q.type)).size;

  return (
    <>
      <div className="page-head">
        <h1>上海版中学学习站</h1>
        <p className="sub">上海版全学科 · 知识图谱与中考题型</p>
      </div>

      <div className="grid grid-3 mt16">
        <div className="card">
          <div className="stat-num">{realKps.length}</div>
          <div className="stat-label">知识点</div>
        </div>
        <div className="card">
          <div className="stat-num">{allQuestions.length}</div>
          <div className="stat-label">题目</div>
        </div>
        <div className="card">
          <div className="stat-num">{typeCount}</div>
          <div className="stat-label">题型</div>
        </div>
      </div>

      {subjects.map((subject) => {
        const data = perSubject[subject] ?? { kps: [], questions: [] };
        const semesters = semestersOf(subject);
        const subjectKps = data.kps.filter((k) => k.status !== "stub");
        return (
          <div className="card mt16" key={subject}>
            <div className="row" style={{ justifyContent: "space-between", flexWrap: "wrap" }}>
              <h2 style={{ fontSize: 17 }}>{subjectLabel(subject)}</h2>
              <span className="small faint">
                {subjectKps.length} 知识点 · {data.questions.length} 题
              </span>
            </div>
            <div className="course-grid mt8">
              {semesters.map((s) => {
                const count = data.kps.filter(
                  (k) => k.grade === s.grade && k.semester === s.semester
                ).length;
                return (
                  <Link
                    key={`${subject}-${s.grade}-${s.semester}`}
                    className="course-tile"
                    href={`/${subject}/g${s.grade}/s${s.semester}`}
                  >
                    <span className="course-name">{s.label}</span>
                    <span className="course-meta">{count} 个知识点</span>
                  </Link>
                );
              })}
            </div>
          </div>
        );
      })}

      <div className="card mt16">
        <h2 style={{ fontSize: 17 }}>快捷入口</h2>
        <div className="grid-2 grid mt8">
          <Link className="kp-card" href={DEFAULT_MAP_HREF}>
            <span className="badge">图谱</span>
            <h3>数学知识地图</h3>
            <p className="small muted" style={{ margin: 0 }}>查看各学期知识点与学习路径</p>
          </Link>
          <Link className="kp-card" href="/question-bank">
            <span className="badge">题型</span>
            <h3>题型库</h3>
            <p className="small muted" style={{ margin: 0 }}>按卷面题型筛选全部题目</p>
          </Link>
        </div>
      </div>
    </>
  );
}
