import { Suspense } from "react";
import { AuthForm } from "@/components/auth-form";

export const metadata = { title: "Sign in | MedVision AI" };

export default function LoginPage() {
  return <main className="min-h-screen grid place-items-center px-4 py-10" style={{background:"#09111d"}}>
    <Suspense fallback={<div className="text-sm text-slate-400">Loading secure sign-in…</div>}>
      <AuthForm />
    </Suspense>
  </main>;
}
