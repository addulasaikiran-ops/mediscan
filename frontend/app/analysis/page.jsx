import Link from "next/link";
import {Sidebar} from "@/components/sidebar";
import {Topbar} from "@/components/topbar";
import {SecureImageUpload} from "@/components/secure-image-upload";
import {ArrowLeft,ShieldAlert} from "lucide-react";

export default function AnalysisPage(){return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content max-w-5xl"><Link href="/" className="text-xs text-slate-500 inline-flex items-center gap-2 mb-6"><ArrowLeft size={13}/>Dashboard</Link><p className="eyebrow">IMAGE ANALYSIS</p><h1 className="text-3xl font-semibold mt-2">Research image workspace</h1><p className="muted text-sm mt-2 mb-7">Secure, authenticated image intake. Model inference is not connected yet.</p><SecureImageUpload/><div className="panel p-5 mt-5 flex gap-3"><ShieldAlert size={18} className="text-[#e6bd70] shrink-0"/><p className="text-xs text-slate-400 leading-5">Research use only. Upload only synthetic or appropriately authorized, de-identified images. The service validates and stores the file privately, then queues a job; it does not produce a diagnosis or prediction.</p></div></main></div></div>}
