import { useState } from "react";
import { Hand, MousePointerClick, Sparkles } from "lucide-react";

function App() {
  const [count, setCount] = useState(0);

  return (
    <main className="min-h-screen flex flex-col items-center justify-center gap-4 bg-slate-50 p-8 text-center font-sans text-slate-800">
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
    </main>
  );
}

export default App;
