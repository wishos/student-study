import {
  listSubjects,
  loadAllKnowledgePoints,
  loadAllQuestions,
} from "@/lib/content";
import HomeDashboard from "@/components/HomeDashboard";

// 内容包按运行时读取，避免构建期扫描全部学科内容导致云端构建超时。
export const dynamic = "force-dynamic";

export default function HomePage() {
  const subjects = listSubjects();
  const perSubject = Object.fromEntries(
    subjects.map((s) => [
      s,
      {
        kps: loadAllKnowledgePoints(undefined, undefined, s),
        questions: loadAllQuestions(s),
      },
    ])
  );
  return <HomeDashboard subjects={subjects} perSubject={perSubject} />;
}
