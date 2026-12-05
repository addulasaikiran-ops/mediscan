import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { Clock3 } from "lucide-react";

export default function HistoryPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content">
    <p className="eyebrow">RESEARCH HISTORY</p><h1 className="text-3xl font-semibold mt-2">Analysis history</h1><p className="muted text-sm mt-2 mb-7">Review previous research runs and their provenance.</p>
    <div className="panel p-10 text-center"><Clock3 size={28} className="text-[#63d5c6] mx-auto"/><h2 className="text-lg font-semibold mt-4">No saved analyses</h2><p className="text-xs text-slate-500 mt-2">Analysis history becomes available after database and authenticated API integration.</p></div>
  </main></div></div>;
}
