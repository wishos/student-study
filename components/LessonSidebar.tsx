import Link from "next/link";
import type { SidebarData } from "@/lib/content";

/** 详情页左侧本册目录：默认跟随当前学科、当前学期，高亮当前知识点 */
export default function LessonSidebar({ data }: { data: SidebarData }) {
  return (
    <aside className="lesson-sidebar" aria-label="本册课程目录">
      <div className="sidebar-head">
        <span className="sidebar-subject">{data.subjectName}</span>
        <span className="sidebar-sem">{data.semesterLabel}</span>
      </div>

      <div className="sidebar-sems">
        {data.semesters.map((s) => (
          <Link
            key={s.label}
            href={s.href}
            className={s.active ? "active" : undefined}
          >
            {s.label}
          </Link>
        ))}
      </div>

      <nav className="sidebar-toc">
        {data.chapters.map((ch, i) => (
          <div className="sidebar-chapter" key={i}>
            <div className="sidebar-ch-title">{ch.title}</div>
            {ch.items.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                className={`sidebar-item${item.active ? " active" : ""}`}
                aria-current={item.active ? "page" : undefined}
              >
                <span className="sidebar-no">{item.no}</span>
                <span className="sidebar-name">{item.title}</span>
              </Link>
            ))}
          </div>
        ))}
      </nav>
    </aside>
  );
}
