"use client";

import { useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import { Activity, LoaderCircle, LockKeyhole, Mail } from "lucide-react";

export function AuthForm() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const [mode, setMode] = useState("signin");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setBusy(true); setError(""); setMessage("");
    try {
      const supabase = createClient();
      if (mode === "signup") {
        const { data, error: authError } = await supabase.auth.signUp({ email, password });
        if (authError) throw authError;
        if (!data.session) {
          setMessage("Account created. Check your email to confirm your address, then sign in.");
        } else {
          router.replace("/");
          router.refresh();
        }
      } else {
        const { error: authError } = await supabase.auth.signInWithPassword({ email, password });
        if (authError) throw authError;
        const next = searchParams.get("next");
        router.replace(next && next.startsWith("/") && !next.startsWith("//") ? next : "/");
        router.refresh();
      }
    } catch (e) {
      setError(e.message || "Authentication failed. Please try again.");
    } finally {
      setBusy(false);
    }
  }

  return <div className="panel w-full max-w-md p-7 md:p-8">
    <div className="flex items-center gap-3 mb-7">
      <span className="brand-mark"><Activity size={20}/></span>
      <div><p className="font-semibold tracking-wide">MEDVISION <span className="text-[#31c6b0]">AI</span></p><p className="text-[10px] text-slate-500">SECURE RESEARCH WORKSPACE</p></div>
    </div>
    <p className="eyebrow">ACCOUNT ACCESS</p>
    <h1 className="text-2xl font-semibold mt-2">{mode === "signin" ? "Welcome back" : "Create your account"}</h1>
    <p className="muted text-xs mt-2 mb-6">Use an individual account to access your private research workspace.</p>
    <form onSubmit={submit} className="space-y-4">
      <label className="block"><span className="text-xs text-slate-300">Email address</span><span className="flex items-center gap-2 mt-2 rounded-lg border border-[#344a5f] bg-[#0d1927] px-3"><Mail size={15} className="text-slate-500"/><input required type="email" autoComplete="email" value={email} onChange={e=>setEmail(e.target.value)} className="w-full bg-transparent py-3 text-sm outline-none" placeholder="you@example.com"/></span></label>
      <label className="block"><span className="text-xs text-slate-300">Password</span><span className="flex items-center gap-2 mt-2 rounded-lg border border-[#344a5f] bg-[#0d1927] px-3"><LockKeyhole size={15} className="text-slate-500"/><input required minLength={8} type="password" autoComplete={mode === "signin" ? "current-password" : "new-password"} value={password} onChange={e=>setPassword(e.target.value)} className="w-full bg-transparent py-3 text-sm outline-none" placeholder="At least 8 characters"/></span></label>
      <button disabled={busy} className="primary-button w-full justify-center disabled:opacity-50" type="submit">{busy?<LoaderCircle size={15} className="animate-spin"/>:null}{mode === "signin" ? "Sign in" : "Create account"}</button>
    </form>
    {error?<p role="alert" className="text-xs text-rose-300 mt-4">{error}</p>:null}
    {message?<p role="status" className="text-xs text-[#8de4d8] mt-4">{message}</p>:null}
    <p className="text-xs text-slate-500 text-center mt-6">{mode === "signin" ? "New to Mediscan?" : "Already registered?"} <button type="button" className="text-[#63d5c6] underline underline-offset-4" onClick={()=>{setMode(mode === "signin" ? "signup" : "signin");setError("");setMessage("");}}>{mode === "signin" ? "Create an account" : "Sign in"}</button></p>
    <p className="text-[10px] text-slate-600 leading-5 mt-6">Research use only. This prototype is not a medical device and must not be used for diagnosis or treatment decisions.</p>
  </div>;
}
