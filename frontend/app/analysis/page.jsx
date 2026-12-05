import Link from "next/link";
import {Sidebar} from "@/components/sidebar";
import {Topbar} from "@/components/topbar";
import {ImageValidator} from "@/components/image-validator";
import {ArrowLeft,ShieldAlert} from "lucide-react";

export default function AnalysisPage(){return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><main className="content max-w-5xl"><Link href="/" className="text-xs text-slate-500 inline-flex items-center gap-2 mb-6"><ArrowLeft size={13}/>Dashboard</Link><p className="eyebrow">IMAGE ANALYSIS</p><h1 className="text-3xl font-semibold mt-2">Research image workspace</h1><p className="muted text-sm mt-2 mb-7">Validate sample image files locally. Model inference and secure research storage are not connected.</p><ImageValidator/><div className="panel p-5 mt-5 flex gap-3"><ShieldAlert size={18} className="text-[#e6bd70] shrink-0"/><p className="text-xs text-slate-400 leading-5">Use only synthetic or appropriately authorized, non-identifiable sample images in this development environment. The API endpoint is unauthenticated, does not persist files, and must not receive patient data.</p></div></main></div></div>}
