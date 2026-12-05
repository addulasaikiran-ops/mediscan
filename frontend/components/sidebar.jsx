import Link from "next/link";
import { Activity, BrainCircuit, ChartNoAxesCombined, Clock3, FlaskConical, LayoutDashboard, Settings, ShieldCheck, UploadCloud } from "lucide-react";

const items = [
  { label: "Dashboard", href: "/", icon: LayoutDashboard, active: true },
  { label: "Image analysis", href: "/analysis", icon: UploadCloud },
  { label: "Explainability", href: "/explainability", icon: Activity },
  { label: "Model laboratory", href: "/models", icon: BrainCircuit },
  { label: "Analytics", href: "/analytics", icon: ChartNoAxesCombined },
  { label: "Research history", href: "/history", icon: Clock3 }
];

export function Sidebar() {
  return (
    <aside className="sidebar">
      <Link href="/" className="flex items-center gap-3 px-2 no-underline text-white mb-10">
        <span className="brand-mark">M</span>
        <span className="brand-copy"><strong className="block text-sm tracking-wide">MEDVISION <span className="text-[#31c6b0]">AI</span></strong><span className="text-[10px] text-slate-500">RESEARCH WORKSPACE</span></span>
      </Link>
      <p className="side-caption px-3 mb-3 text-[9px] font-bold tracking-[.18em] text-slate-600">WORKSPACE</p>
      <nav className="space-y-1">
        {items.map(({ label, href, icon: Icon, active }) => (
          <Link key={href} href={href} className={`nav-link ${active ? "active" : ""}`}>
            <Icon size={17} strokeWidth={1.8} /><span className="nav-label">{label}</span>
          </Link>
        ))}
      </nav>
      <div className="mt-auto">
        <div className="panel p-3 mb-4">
          <div className="flex items-center gap-2 text-xs text-slate-300"><ShieldCheck size={15} className="text-[#31c6b0]" /> Research safeguards</div>
          <p className="text-[10px] leading-5 text-slate-500 mt-2">Research use only. Not validated for clinical decisions.</p>
        </div>
        <Link href="/settings" className="nav-link"><Settings size={17}/><span className="nav-label">Settings</span></Link>
        <div className="brand-copy px-3 pt-4 text-[10px] text-slate-600">MEDVISION AI · EARLY ACCESS</div>
      </div>
    </aside>
  );
}
