import { useCallback, useEffect, useState } from "react";
import StatusCard from "./components/StatusCard.jsx";
import { fetchBackendHealth, getHealthEndpoint } from "./services/api.js";

export default function App() {
  const [status, setStatus] = useState("checking");
  const [healthData, setHealthData] = useState(null);
  const [latencyMs, setLatencyMs] = useState(null);
  const [errorMessage, setErrorMessage] = useState("");
  const [lastCheckedAt, setLastCheckedAt] = useState(null);

  const checkConnection = useCallback(async () => {
    setStatus("checking");
    setErrorMessage("");
    try {
      const result = await fetchBackendHealth();
      setHealthData(result.data);
      setLatencyMs(result.latencyMs);
      setStatus("connected");
    } catch (error) {
      setHealthData(null);
      setLatencyMs(null);
      setErrorMessage(
        error instanceof Error ? error.message : "Network error"
      );
      setStatus("disconnected");
    } finally {
      setLastCheckedAt(new Date());
    }
  }, []);

  useEffect(() => {
    checkConnection();
  }, [checkConnection]);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-4xl flex-wrap items-center justify-between gap-4 px-6 py-5">
          <div>
            <h1 className="text-xl font-bold tracking-tight text-slate-900">
              Abhimo Voice AI
            </h1>
            <p className="mt-0.5 text-sm text-slate-600">
              Abhimo Technologies Private Limited, Mangaluru
            </p>
          </div>
          <span className="rounded-full border border-indigo-200 bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-700">
            Phase 1 &mdash; Foundation
          </span>
        </div>
      </header>

      <main className="mx-auto max-w-4xl space-y-6 px-6 py-10">
        <StatusCard
          status={status}
          healthData={healthData}
          latencyMs={latencyMs}
          endpoint={getHealthEndpoint()}
          errorMessage={errorMessage}
          lastCheckedAt={lastCheckedAt}
          onRetry={checkConnection}
        />

        <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="text-base font-semibold text-slate-900">
            Project Scope
          </h2>
          <p className="mt-2 text-sm leading-relaxed text-slate-600">
            Intelligent AI receptionist foundation for inventory and fixed asset
            management software serving banks and financial institutions. This
            phase validates the FastAPI backend, React + Vite + Tailwind CSS
            frontend, environment configuration, and live health-check
            connectivity.
          </p>
        </section>
      </main>
    </div>
  );
}
