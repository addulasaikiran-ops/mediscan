import Link from "next/link";
import { ArrowUpRight, ArrowRight, BrainCircuit, ChartNoAxesCombined, Clock3, FileImage, FlaskConical, ShieldCheck, UploadCloud } from "lucide-react";

const stats = [
  { label: "Analyses completed", value: "—", note: "No connected data yet", icon: FileImage },
  { label: "Registered models", value: "0", note: "No model artifacts registered", icon: BrainCircuit },
  { label: "Experiments", value: "0", note: "Tracking not connected", icon: FlaskConical },
  { label: "Evaluation status", value: "Pending", note: "Awaiting validated results", icon: ChartNoAxesCombined }
];

export function Dashboard() {
  return (
    <main className="content">
      <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-5 mb-8">
        <div><p className="eyebrow mb-3">RESEARCH OVERVIEW · 01</p><h1 className="text-3xl md:text-[38px] font-semibold tracking-[-.045em]">Good research starts with <span className="text-[#31c6b0]">clarity.</span></h1><p className="muted text-sm mt-3 max-w-xl leading-6">A workspace for exploring chest X-ray machine learning, model evaluation, and explainability. Your research environment is ready to configure.</p></div>
        <Link href="/analysis" className="primary-button w-fit"><UploadCloud size={15}/> Start an analysis <ArrowUpRight size={14}/></Link>
      </div>

      <div className="rounded-xl border border-[#705b32] bg-[#211d16] px-4 py-3 flex gap-3 items-start mb-7">
        <ShieldCheck className="text-[#e6bd70] mt-0.5 shrink-0" size={17}/>
        <div><p className="text-xs font-bold text-[#f0d39c]">Research use only — not for clinical decision-making</p><p className="text-[11px] leading-5 text-[#b9a782] mt-1">This platform is an educational research prototype. Model outputs are not diagnoses, may be incorrect, and must not guide patient care.</p></div>
      </div>

      <section className="grid-cards mb-6">
        {stats.map(({label,value,note,icon:Icon}) => <article key={label} className="panel p-5">
          <div className="flex items-center justify-between mb-5"><span className="text-[11px] text-slate-400">{label}</span><span className="h-8 w-8 rounded-lg bg-[#1c3342] grid place-items-center text-[#63d5c6]"><Icon size={16}/></span></div>
          <div className="stat-value">{value}</div><p className="text-[10px] text-slate-500 mt-2">{note}</p>
        </article>)}
      </section>

      <section className="two-col">
        <div className="panel p-5 md:p-6">
          <div className="flex items-center justify-between mb-5"><div><p className="eyebrow">GETTING STARTED</p><h2 className="text-lg font-semibold mt-2">Research workflow</h2></div><span className="pill">SETUP</span></div>
          <div className="space-y-4">
            {[
              ["01","Review dataset governance","Confirm access terms, labels, and patient-level identifiers."],
              ["02","Register a model","Add a versioned model artifact and its evaluation metadata."],
              ["03","Run a research analysis","Validate an image and select an available model version."],
              ["04","Review explainability","Inspect Grad-CAM alongside the original image and limitations."]
            ].map(([n,title,desc],i)=><div key={n} className="flex gap-4 border-b border-[#26384b] pb-4 last:border-0 last:pb-0">
              <span className="text-xs font-bold text-[#4dcdbb] pt-1">{n}</span><div className="flex-1"><h3 className="text-sm font-medium text-slate-200">{title}</h3><p className="text-[11px] text-slate-500 mt-1 leading-5">{desc}</p></div><span className="text-[10px] text-slate-600">{i===0?"NEXT":"PENDING"}</span>
            </div>)}
          </div>
        </div>

        <div className="panel p-5 md:p-6">
          <p className="eyebrow">PLATFORM STATUS</p><h2 className="text-lg font-semibold mt-2 mb-5">Services & integrations</h2>
          <div className="space-y-4">
            {[
              ["Frontend workspace","Available","ready"],
              ["Inference API","Not connected","pending"],
              ["PostgreSQL","Not configured","pending"],
              ["Private image storage","Not configured","pending"],
              ["MLflow tracking","Not configured","pending"]
            ].map(([name,status,state])=><div key={name} className="flex justify-between items-center gap-3"><span className="text-xs text-slate-300">{name}</span><span className={state==="ready"?"text-[10px] text-[#6ed8c7]":"text-[10px] text-slate-500"}>{state==="ready"?"● ":"○ "}{status}</span></div>)}
          </div>
          <div className="border-t border-[#26384b] mt-5 pt-4"><Link href="/models" className="text-xs text-[#63d5c6] flex items-center gap-2 hover:gap-3 transition-all">Explore model laboratory <ArrowRight size={13}/></Link></div>
        </div>
      </section>

      <section className="panel p-5 md:p-6 mt-5">
        <div className="flex items-center justify-between gap-3"><div><p className="eyebrow">RECENT ACTIVITY</p><h2 className="text-lg font-semibold mt-2">Your research timeline</h2></div><Clock3 size={18} className="text-slate-500"/></div>
        <div className="py-12 text-center"><div className="mx-auto h-11 w-11 rounded-full bg-[#1a2c3c] grid place-items-center text-slate-500"><FileImage size={19}/></div><p className="text-sm text-slate-300 mt-4">No analyses yet</p><p className="text-xs text-slate-500 mt-1">Completed research runs will appear here when the API and model registry are connected.</p></div>
      </section>
      <p className="text-[10px] text-slate-600 text-center mt-8">MEDVISION AI · EDUCATIONAL AND RESEARCH PROTOTYPE · NO CLINICAL VALIDATION</p>
    </main>
  );
}
