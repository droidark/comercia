export type BackendHealth = {
  status: 'ok';
  service: string;
  version: string;
};

export type DebugRun = {
  execution_id: string;
  status: 'completed';
  data_mode: 'synthetic';
  verified: false;
  message: string;
  objective_mxn: number;
  trace: string[];
};

const apiBaseUrl = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${apiBaseUrl}${path}`, init);
  if (!response.ok) throw new Error(`Graph Engine API respondió ${response.status}`);
  return response.json() as Promise<T>;
}

export const getHealth = () => request<BackendHealth>('/api/v1/health');

export const createDebugRun = () => request<DebugRun>('/api/v1/runs', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    problem: 'cvrptw',
    algorithm: 'leiden',
    seed: 42,
    time_limit_seconds: 30,
    weights: { client: 0.35, producer: 0.20, transport: 0.35, platform: 0.10 },
  }),
});

