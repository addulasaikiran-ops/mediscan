import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { BrainCircuit, FlaskConical } from "lucide-react";

export default function ModelsPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content">
    <p className="eyebrow">MODEL LABORATORY</p><h1 className="text-3xl font-semibold mt-2">Model registry</h1><p className="muted text-sm mt-2 mb-7">Track architecture, artifact provenance, evaluation, and model versions.</p>
    <div className="grid md:grid-cols-2 gap-4">
      {["ResNet50","DenseNet121"].map(name=><div className="panel p-5" key={name}><div className="flex items-center justify-between"><div className="h-10 w-10 rounded-xl bg-[#1b3342] grid place-items-center text-[#62d5c6]"><BrainCircuit size={19}/></div><span className="pill">PLANNED</span></div><h2 className="text-base font-semibold mt-5">{name}</h2><p className="text-xs text-slate-500 mt-2">Candidate transfer-learning architecture. No trained weights or validated evaluation metrics are registered.</p></div>)}
    </div>
    <div className="panel p-5 mt-5 flex gap-3"><FlaskConical size={18} className="text-[#62d5c6]"/><p className="text-xs text-slate-400 leading-5">Model performance will remain blank until real experiments are trained, evaluated, and documented. No sample metrics are fabricated.</p></div>
  </main></div></div>;
}
