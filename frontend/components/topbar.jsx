"use client";
import {Bell,LogOut,Search} from "lucide-react";
import {useRouter} from "next/navigation";
import {createClient} from "@/lib/supabase/client";
export function Topbar(){
  const router=useRouter();
  async function signOut(){
    try{const supabase=createClient();await supabase.auth.signOut();router.replace("/login");router.refresh();}
    catch(error){console.error("Sign out failed",error);}
  }
  return <header className="topbar"><div className="flex items-center gap-2 text-xs text-slate-500"><span className="hidden sm:inline">Research workspace</span><span className="text-slate-700">/</span><span className="text-slate-300">Overview</span></div><div className="flex items-center gap-4"><div className="hidden md:flex items-center gap-2 rounded-lg border border-[#26384b] bg-[#101d2b] px-3 py-2 text-[11px] text-slate-500"><Search size={13}/>Search workspace</div><button aria-label="Notifications" className="text-slate-400"><Bell size={17}/></button><button type="button" onClick={signOut} className="secondary-button flex items-center gap-2"><LogOut size={14}/>Sign out</button></div></header>;
}
