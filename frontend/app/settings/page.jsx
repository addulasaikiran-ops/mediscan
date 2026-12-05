import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { Settings2, ShieldCheck } from "lucide-react";

export default function SettingsPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content">
    <p className="eyebrow">PREFERENCES</p><h1 className="text-3xl font-semibold mt-2">Settings</h1><p className="muted text-sm mt-2 mb-7">Application configuration and data governance.</p>
    <div className="grid md:grid-cols-2 gap-4"><section className="panel p-5"><Settings2 size={20} className="text-[#63d5c6]"/><h2 className="font-semibold mt-4">Workspace</h2><p className="text-xs text-slate-500 mt-2">User profiles and preferences will be available after authentication is configured.</p></section><section className="panel p-5"><ShieldCheck size={20} className="text-[#63d5c6]"/><h2 className="font-semibold mt-4">Privacy and data</h2><p className="text-xs text-slate-500 mt-2">Private storage, retention, export, and deletion controls must be implemented before handling sensitive images.</p></section></div>
  </main></div></div>;
}
