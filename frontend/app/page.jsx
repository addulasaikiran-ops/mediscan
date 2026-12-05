import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";
import { Dashboard } from "@/components/dashboard";

export default function HomePage() {
  return <div className="app-shell"><Sidebar/><div className="main-area"><Topbar/><Dashboard/></div></div>;
}
