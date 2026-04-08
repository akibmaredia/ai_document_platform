export type BackendHealth = {
  status: string;
  service: string;
  environment: string;
  version: string;
  database: string;
  redis: string;
  objectStorage: string;
};

const defaultApiBaseUrl = "http://localhost:8000";

function getApiBaseUrl() {
  return process.env.API_BASE_URL ?? process.env.NEXT_PUBLIC_API_BASE_URL ?? defaultApiBaseUrl;
}

export async function fetchBackendHealth(): Promise<BackendHealth> {
  try {
    const response = await fetch(`${getApiBaseUrl()}/health`, {
      cache: "no-store",
    });

    if (!response.ok) {
      throw new Error(`Health check failed with ${response.status}`);
    }

    return (await response.json()) as BackendHealth;
  } catch {
    return {
      status: "offline",
      service: "api",
      environment: "unknown",
      version: "unavailable",
      database: "offline",
      redis: "offline",
      objectStorage: "offline",
    };
  }
}
