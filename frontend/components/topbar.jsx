import { Bell, Search } from "lucide-react";

export function Topbar() {
  return (
    <header className="topbar">
      <div className="flex items-center gap-2 text-xs text-slate-500"><span className="hidden sm:inline">Research workspace</span><span className="text-slate-700">/</span><span className="text-slate-300">Overview</span></div>
      <div className="flex items-center gap-4">
        <div className="hidden md:flex items-center gap-2 rounded-lg border border-[#26384b] bg-[#101d2b] px-3 py-2 text-[11px] text-slate-500"><Search size={13}/> Search workspace <span className="ml-5 text-slate-600">⌘ K</span></div>
        <button aria-label="Notifications" className="text-slate-400"><Bell size={17}/></button>
        <div className="h-8 w-8 rounded-full bg-[#1e3b4a] border border-[#356174] grid place-items-center text-[11px] font-bold text-[#8de4d8]">RA</div>
      </div>
    </header>
  );
}
