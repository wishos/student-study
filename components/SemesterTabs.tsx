import Link from "next/link";
import { semesterMapHref, type SemesterItem } from "@/lib/href";

export default function SemesterTabs({
  semesters,
  current,
  counts,
  subject = "math",
}: {
  semesters: SemesterItem[];
  current: { grade: number; semester: number };
  counts: Record<string, number>;
  subject?: string;
}) {
  return (
    <div className="card">
      <div className="row" style={{ justifyContent: "space-between", flexWrap: "wrap" }}>
        <strong>学期切换</strong>
      </div>
      <div className="row mt8" style={{ flexWrap: "wrap", gap: 8 }}>
        {semesters.map((x) => {
          const active = x.grade === current.grade && x.semester === current.semester;
          const n = counts[`${x.grade}-${x.semester}`] ?? 0;
          return (
            <Link
              key={`${x.grade}-${x.semester}`}
              href={semesterMapHref(x.grade, x.semester, subject)}
              className={`badge ${active ? "zone-zpd" : ""}`}
              style={active ? { fontWeight: 700 } : undefined}
            >
              {x.label} · {n} 节点
            </Link>
          );
        })}
      </div>
    </div>
  );
}
