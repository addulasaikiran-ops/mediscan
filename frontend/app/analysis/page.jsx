import Link from "next/link";
import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { ArrowLeft, FileImage, ShieldAlert, UploadCloud } from "lucide-react";

export default function AnalysisPage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content max-w-5xl">
    <Link href="/" className="text-xs text-slate-500 inline-flex items-center gap-2 mb-6"><ArrowLeft size={13}/> Dashboard</Link>
    <p className="eyebrow">IMAGE ANALYSIS</p><h1 className="text-3xl font-semibold mt-2">Research image workspace</h1><p className="muted text-sm mt-2 mb-7">Image intake and validation workflow. Model inference becomes available after a model artifact and secured backend are configured.</p>
    <div className="panel p-8 md:p-12 text-center border-dashed">
      <div className="mx-auto h-14 w-14 rounded-2xl bg-[#1b3342] grid place-items-center text-[#62d5c6]"><UploadCloud size={25}/></div>
      <h2 className="text-lg font-semibold mt-5">Upload workflow not connected yet</h2>
      <p className="text-xs text-slate-500 max-w-md mx-auto mt-2 leading-6">The secure upload API and private storage integration are not configured. This screen intentionally does not accept or retain medical images yet.</p>
      <span className="pill mt-5">BACKEND INTEGRATION PENDING</span>
    </div>
    <div className="panel p-5 mt-5 flex gap-3"><ShieldAlert size={18} className="text-[#e6bd70] shrink-0"/><p className="text-xs text-slate-400 leading-5">Do not upload patient images to this unconfigured prototype. Use only appropriately authorized, de-identified research data after storage and access controls are implemented.</p></div>
  </main></div></div>;
}
