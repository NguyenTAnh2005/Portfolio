import { useState } from "react";
import { Hand, MousePointerClick, Sparkles, Loader2, CheckCircle2, AlertCircle, Server } from "lucide-react";
import useFetch from "@/hooks/useFetch";

function App() {
  const [count, setCount] = useState(0);
  const { data, loading, error } = useFetch("/health");

  return (
    <main className="min-h-screen flex flex-col items-center justify-center gap-6 bg-slate-50 p-8 text-center font-sans text-slate-800">
      <h1 className="flex items-center gap-2 text-3xl font-bold">
        <Hand className="h-8 w-8 text-amber-500" />
        Chào mừng đến với dự án FE
        <Sparkles className="h-6 w-6 text-yellow-400" />
      </h1>

      <p className="text-slate-600">
        Chỉnh sửa <code className="rounded bg-slate-200 px-1.5 py-0.5 text-sm">src/App.jsx</code> và lưu lại để thử{" "}
        <b className="text-indigo-600">HMR</b>.
      </p>

      <button
        type="button"
        onClick={() => setCount((c) => c + 1)}
        className="flex items-center gap-2 rounded-lg bg-indigo-500 px-5 py-2.5 text-white font-medium shadow-sm transition hover:bg-indigo-600 active:scale-95 cursor-pointer"
      >
        <MousePointerClick className="h-5 w-5" />
        Bạn đã bấm {count} lần
      </button>

      {/* Card trạng thái API — map trực tiếp 3 state của useFetch */}
      <section className="w-full max-w-md rounded-xl border border-slate-200 bg-white p-5 text-left shadow-sm">
        <header className="mb-3 flex items-center gap-2 border-b border-slate-100 pb-3">
          <Server className="h-5 w-5 text-indigo-500" />
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Trạng thái API</h2>
          <code className="ml-auto rounded bg-slate-100 px-2 py-0.5 text-xs text-slate-500">GET /api/health</code>
        </header>

        {loading && (
          <div className="flex items-center gap-2 text-sm text-slate-500">
            <Loader2 className="h-4 w-4 animate-spin text-indigo-500" />
            Đang kiểm tra kết nối...
          </div>
        )}

        {!loading && error && (
          <div className="flex items-start gap-2 rounded-lg bg-red-50 p-3 text-sm text-red-700">
            <AlertCircle className="mt-0.5 h-4 w-4 shrink-0" />
            <div className="min-w-0">
              <p className="font-medium">Không gọi được API</p>
              <p className="break-words text-red-600/80">{error}</p>
            </div>
          </div>
        )}

        {!loading && !error && (
          <div className="space-y-2">
            <div className="flex items-center gap-2 text-sm font-medium text-emerald-600">
              <CheckCircle2 className="h-4 w-4" />
              API hoạt động bình thường
            </div>
            <pre className="overflow-x-auto rounded-lg bg-slate-900 p-3 text-xs text-slate-100">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </section>
    </main>
  );
}

export default App;
