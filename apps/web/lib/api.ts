const PRODUCTION_API_URL = "https://api-contract-33s9.onrender.com/api/v1";
const LOCAL_API_URL = "http://localhost:8000/api/v1";

function defaultApiUrl(): string {
  if (typeof window !== "undefined") {
    const host = window.location.hostname;
    if (host === "localhost" || host === "127.0.0.1") return LOCAL_API_URL;
    return PRODUCTION_API_URL;
  }
  return process.env.NODE_ENV === "production" ? PRODUCTION_API_URL : LOCAL_API_URL;
}

export const API_BASE = (process.env.NEXT_PUBLIC_API_URL || defaultApiUrl()).replace(/\/+$/, "");

const TOKEN_KEY = "acs_token";

export function getStoredToken(): string | null {
  if (typeof window === "undefined") return null;
  return window.localStorage.getItem(TOKEN_KEY);
}

export function setStoredToken(token: string): void {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(TOKEN_KEY, token);
}

export function clearStoredToken(): void {
  if (typeof window === "undefined") return;
  window.localStorage.removeItem(TOKEN_KEY);
}
