import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { ChartNoAxesCombined } from "lucide-react";

export default function AnalyticsPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content">
    <p className="eyebrow">RESEARCH ANALYTICS</p><h1 className="text-3xl font-semibold mt-2">Evaluation overview</h1><p className="muted text-sm mt-2 mb-7">Metrics are populated only from recorded experiment outputs.</p>
    <div className="panel p-10 text-center"><ChartNoAxesCombined size={30} className="text-[#63d5c6] mx-auto"/><h2 className="text-lg font-semibold mt-4">No evaluation results registered</h2><p className="text-xs text-slate-500 mt-2">ROC-AUC, sensitivity, specificity, precision, recall, F1, and calibration charts will appear after a real experiment is evaluated.</p></div>
  </main></div></div>;
}
