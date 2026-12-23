const STATUS_STYLES = {
  checking: {
    badge: "bg-amber-100 text-amber-800 border-amber-200",
    dot: "bg-amber-500 animate-pulse",
    label: "Checking",
  },
  connected: {
    badge: "bg-emerald-100 text-emerald-800 border-emerald-200",
    dot: "bg-emerald-500",
    label: "Connected",
  },
  disconnected: {
    badge: "bg-rose-100 text-rose-800 border-rose-200",
    dot: "bg-rose-500",
    label: "Disconnected",
  },
};

export default function StatusCard({
  status,
  healthData,
  latencyMs,
  endpoint,
  errorMessage,
  lastCheckedAt,
  onRetry,
}) {
  const style = STATUS_STYLES[status] || STATUS_STYLES.disconnected;

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-100 pb-4">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">
            Backend Connection Status
          </h2>
          <p className="mt-1 text-xs font-mono text-slate-500">{endpoint}</p>
        </div>

        <div className="flex items-center gap-3">
          <span
            className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm font-medium ${style.badge}`}
          >
            <span className={`h-2 w-2 rounded-full ${style.dot}`} />
            {style.label}
          </span>
          <button
            type="button"
            onClick={onRetry}
            disabled={status === "checking"}
            className="rounded-lg border border-slate-300 bg-white px-3.5 py-1.5 text-sm font-medium text-slate-700 transition hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {status === "checking" ? "Checking..." : "Refresh"}
          </button>
        </div>
      </div>

      {status === "connected" && healthData && (
        <dl className="mt-5 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <div className="rounded-xl bg-slate-50 p-4">
            <dt className="text-xs font-medium uppercase tracking-wide text-slate-500">
              Service
            </dt>
            <dd className="mt-1 text-sm font-semibold text-slate-900">
              {healthData.service}
            </dd>
          </div>

          <div className="rounded-xl bg-slate-50 p-4">
            <dt className="text-xs font-medium uppercase tracking-wide text-slate-500">
              Version
            </dt>
            <dd className="mt-1 text-sm font-semibold text-slate-900">
              {healthData.version}
            </dd>
          </div>

          <div className="rounded-xl bg-slate-50 p-4">
            <dt className="text-xs font-medium uppercase tracking-wide text-slate-500">
              Environment
            </dt>
            <dd className="mt-1 text-sm font-semibold capitalize text-slate-900">
              {healthData.environment}
            </dd>
          </div>

          <div className="rounded-xl bg-slate-50 p-4">
            <dt className="text-xs font-medium uppercase tracking-wide text-slate-500">
              Latency
            </dt>
            <dd className="mt-1 text-sm font-semibold text-slate-900">
              {latencyMs} ms
            </dd>
          </div>
        </dl>
      )}

      {status === "disconnected" && (
        <div className="mt-5 rounded-xl border border-rose-200 bg-rose-50 p-4 text-sm text-rose-800">
          <p className="font-medium">Unable to reach the FastAPI backend.</p>
          <p className="mt-1 text-rose-700">
            {errorMessage || "Ensure the backend server is running and CORS is configured."}
          </p>
        </div>
      )}

      {status === "checking" && (
        <p className="mt-5 text-sm text-slate-500">
          Contacting backend health endpoint...
        </p>
      )}

      {lastCheckedAt && (
        <p className="mt-4 text-xs text-slate-400">
          Last checked: {lastCheckedAt.toLocaleTimeString()}
        </p>
      )}
    </section>
  );
}
