import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { Activity, Info } from "lucide-react";

export default function ExplainabilityPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content">
    <p className="eyebrow">EXPLAINABILITY STUDIO</p><h1 className="text-3xl font-semibold mt-2">Model visualization</h1><p className="muted text-sm mt-2 mb-7">Explore class-conditioned Grad-CAM after inference integration.</p>
    <div className="panel min-h-[300px] flex flex-col items-center justify-center text-center p-8"><Activity size={30} className="text-[#63d5c6]"/><h2 className="text-lg font-semibold mt-4">No explanation available</h2><p className="text-xs text-slate-500 max-w-md mt-2 leading-6">A real analysis and compatible model checkpoint are required to generate a Grad-CAM visualization.</p></div>
    <div className="panel p-5 mt-5 flex gap-3"><Info size={17} className="text-[#e6bd70] shrink-0"/><p className="text-xs text-slate-400 leading-5">Grad-CAM highlights features influencing a model score. It does not prove clinical reasoning, disease localization, causality, or prediction correctness.</p></div>
  </main></div></div>;
}
