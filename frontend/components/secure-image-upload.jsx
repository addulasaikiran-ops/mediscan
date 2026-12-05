"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { createClient } from "@/lib/supabase/client";
import { AlertTriangle, CheckCircle2, FileImage, LoaderCircle, UploadCloud } from "lucide-react";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

export function SecureImageUpload() {
  const router = useRouter();
  const [file, setFile] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  async function upload() {
    if (!file) return;
    setBusy(true); setError(""); setSuccess("");
    try {
      const supabase = createClient();
      const { data: { session }, error: sessionError } = await supabase.auth.getSession();
      if (sessionError || !session?.access_token) throw new Error("Your session expired. Sign in again.");
      const body = new FormData();
      body.append("file", file);
      const response = await fetch(`${API_BASE}/scans`, {
        method: "POST",
        headers: { Authorization: `Bearer ${session.access_token}` },
        body,
      });
      const payload = await response.json().catch(() => ({}));
      if (response.status === 401) {
        await supabase.auth.signOut();
        router.replace("/login");
        throw new Error("Your session expired. Please sign in again.");
      }
      if (!response.ok) throw new Error(payload.detail || "Secure upload failed.");
      setSuccess(`Upload saved. Research job ${payload.analysis_job?.status || "queued"}; no model inference has run.`);
      setFile(null);
      router.refresh();
    } catch (e) {
      setError(e.message || "Could not upload the image.");
    } finally {
      setBusy(false);
    }
  }

  return <section className="panel p-6 md:p-8">
    <div className="flex items-start gap-3 mb-5"><div className="h-10 w-10 rounded-xl bg-[#1b3342] grid place-items-center text-[#62d5c6]"><UploadCloud size={19}/></div><div><h2 className="font-semibold">Secure research image upload</h2><p className="text-xs text-slate-500 mt-1">JPEG, PNG, or WEBP · maximum 20 MB · private storage</p></div></div>
    <label className="block rounded-xl border border-dashed border-[#456075] bg-[#0d1927] p-7 text-center cursor-pointer hover:border-[#31c6b0] transition-colors">
      <FileImage size={23} className="mx-auto text-slate-400"/>
      <span className="block text-sm text-slate-200 mt-3">{file ? file.name : "Choose a de-identified research image"}</span>
      <span className="block text-[11px] text-slate-500 mt-1">Uploads are sent to the authenticated backend, not directly to public storage</span>
      <input className="sr-only" type="file" accept="image/png,image/jpeg,image/webp" onChange={e=>{setFile(e.target.files?.[0] || null);setError("");setSuccess("");}}/>
    </label>
    <button type="button" disabled={!file || busy} onClick={upload} className="primary-button mt-4 disabled:opacity-40">{busy?<LoaderCircle size={15} className="animate-spin"/>:<CheckCircle2 size={15}/>}Upload securely</button>
    {error?<p role="alert" className="text-xs text-rose-300 mt-4">{error}</p>:null}
    {success?<p role="status" className="text-xs text-[#8de4d8] mt-4">{success}</p>:null}
    <p className="mt-5 flex gap-2 text-[11px] text-[#c9b78e] leading-5"><AlertTriangle size={15} className="shrink-0 mt-0.5"/>Only upload synthetic or properly authorized, de-identified research images. Uploading does not trigger inference and results are not clinical advice.</p>
  </section>;
}
