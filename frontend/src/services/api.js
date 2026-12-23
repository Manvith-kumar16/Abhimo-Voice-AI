const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000"
).replace(/\/+$/, "");

const API_V1_PREFIX = (
  import.meta.env.VITE_API_V1_PREFIX || "/api/v1"
).replace(/\/+$/, "");

export function getHealthEndpoint() {
  return `${API_BASE_URL}${API_V1_PREFIX}/health`;
}

export async function fetchBackendHealth() {
  const endpoint = getHealthEndpoint();
  const startedAt = performance.now();

  const response = await fetch(endpoint, {
    method: "GET",
    headers: { Accept: "application/json" },
  });

  const latencyMs = Math.round(performance.now() - startedAt);

  if (!response.ok) {
    throw new Error(`HTTP ${response.status} ${response.statusText}`.trim());
  }

  const data = await response.json();
  return { data, latencyMs, endpoint };
}
