import { afterEach, describe, expect, it, vi } from 'vitest';

import { createDebugRun, getHealth } from './api';


afterEach(() => vi.restoreAllMocks());

describe('Graph Engine API client', () => {
  it('reads backend health', async () => {
    const payload = { status: 'ok', service: 'graph-engine-debugger', version: '0.1.0' } as const;
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(JSON.stringify(payload), { status: 200 })));

    await expect(getHealth()).resolves.toEqual(payload);
    expect(fetch).toHaveBeenCalledWith('http://127.0.0.1:8000/api/v1/health', undefined);
  });

  it('creates a synthetic debug run with a reproducible seed', async () => {
    const payload = {
      execution_id: '00000000-0000-4000-8000-000000000042',
      status: 'completed',
      data_mode: 'synthetic',
      verified: false,
      message: 'synthetic',
      objective_mxn: 18106,
      trace: ['seed=42'],
    } as const;
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(JSON.stringify(payload), { status: 200 })));

    await expect(createDebugRun()).resolves.toEqual(payload);
    const [, options] = vi.mocked(fetch).mock.calls[0];
    expect(options?.method).toBe('POST');
    expect(options?.body).toContain('"seed":42');
  });

  it('surfaces HTTP failures', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('down', { status: 503 })));
    await expect(getHealth()).rejects.toThrow('503');
  });
});

