import { notFound } from "next/navigation";
import {
  loadAllKnowledgePoints,
  loadCatalog,
} from "@/lib/content";
import { SEMESTERS } from "@/lib/href";
import GraphMap from "@/components/GraphMap";
import SemesterTabs from "@/components/SemesterTabs";

/** 学期知识地图：动态 grade/semester，展示该学期 DAG + 整册目录 */
export default async function SemesterMapPage({
  params,
}: {
  params: Promise<{ grade: string; semester: string }>;
}) {
  const { grade: g, semester: s } = await params;
  if (!/^g\d+$/.test(g) || !/^s[12]$/.test(s)) notFound();
  const grade = parseInt(g.slice(1), 10);
  const semester = parseInt(s.slice(1), 10);

  const allKps = loadAllKnowledgePoints(undefined, undefined, "math");
  const kps = loadAllKnowledgePoints(grade, semester, "math");
  if (!kps.length) notFound();
  const catalog = loadCatalog(grade, semester, "math");

  return (
    <>
      <SemesterTabs
        semesters={SEMESTERS}
        current={{ grade, semester }}
        subject="math"
        counts={Object.fromEntries(
          SEMESTERS.map((x) => [
            `${x.grade}-${x.semester}`,
            allKps.filter((k) => k.grade === x.grade && k.semester === x.semester).length,
          ])
        )}
      />
      <GraphMap kps={kps} catalog={catalog} allKps={allKps} />
    </>
  );
}
