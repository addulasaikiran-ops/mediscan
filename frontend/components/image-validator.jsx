"use client";
import {useState} from "react";
import {CheckCircle2,FileImage,LoaderCircle,UploadCloud,AlertTriangle} from "lucide-react";

const API_BASE=process.env.NEXT_PUBLIC_API_BASE_URL||"http://localhost:8000/api/v1";
export function ImageValidator(){
  const [file,setFile]=useState(null);
  const [busy,setBusy]=useState(false);
  const [result,setResult]=useState(null);
  const [error,setError]=useState("");
  async function validate(){
    if(!file)return;
    setBusy(true);setError("");setResult(null);
    try{
      const body=new FormData();body.append("file",file);
      const response=await fetch(`${API_BASE}/images/validate`,{method:"POST",body});
      const data=await response.json();
      if(!response.ok)throw new Error(data.detail||"Image validation failed.");
      setResult(data);
    }catch(e){setError(e.message||"Could not reach the local API. Start the FastAPI service and try again.");}
    finally{setBusy(false);}
  }
  return <div className="panel p-6 md:p-8">
    <div className="flex items-start gap-3 mb-5"><div className="h-10 w-10 rounded-xl bg-[#1b3342] grid place-items-center text-[#62d5c6]"><UploadCloud size={19}/></div><div><h2 className="font-semibold">Local image validation</h2><p className="text-xs text-slate-500 mt-1">JPEG, PNG, or WEBP · up to 20 MB · no storage or inference</p></div></div>
    <label className="block rounded-xl border border-dashed border-[#456075] bg-[#0d1927] p-7 text-center cursor-pointer hover:border-[#31c6b0] transition-colors">
      <FileImage size={23} className="mx-auto text-slate-400"/>
      <span className="block text-sm text-slate-200 mt-3">{file?file.name:"Choose a sample research image"}</span>
      <span className="block text-[11px] text-slate-500 mt-1">File is sent to the configured API for in-memory validation only</span>
      <input type="file" accept="image/png,image/jpeg,image/webp" className="sr-only" onChange={e=>{setFile(e.target.files?.[0]||null);setResult(null);setError("");}}/>
    </label>
    <button type="button" disabled={!file||busy} onClick={validate} className="primary-button mt-4 disabled:opacity-40 disabled:cursor-not-allowed">{busy?<LoaderCircle size={15} className="animate-spin"/>:<CheckCircle2 size={15}/>}Validate image</button>
    {error&&<p role="alert" className="text-xs text-rose-300 mt-4">{error}</p>}
    {result&&<div className="mt-5 rounded-xl border border-[#2b665d] bg-[#102a2a] p-4"><p className="text-xs font-semibold text-[#8de4d8]">Image validation passed</p><div className="grid grid-cols-2 gap-3 mt-3 text-[11px]"><div><span className="text-slate-500">Format</span><p className="text-slate-200 mt-1">{result.format}</p></div><div><span className="text-slate-500">Dimensions</span><p className="text-slate-200 mt-1">{result.width} × {result.height}</p></div><div><span className="text-slate-500">File size</span><p className="text-slate-200 mt-1">{(result.size_bytes/1024).toFixed(1)} KB</p></div><div><span className="text-slate-500">Persisted</span><p className="text-slate-200 mt-1">No</p></div></div><p className="text-[10px] text-slate-500 mt-3 break-all">SHA-256: {result.sha256}</p></div>}
    <div className="mt-5 flex gap-2 text-[11px] text-[#c9b78e] leading-5"><AlertTriangle size={15} className="shrink-0 mt-0.5"/>Development-only validation. Do not send patient-identifiable or sensitive medical images. This endpoint is unauthenticated and does not provide persistent storage or analysis.</div>
  </div>;
}
