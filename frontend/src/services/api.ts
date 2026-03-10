import { TokenPair, UserProfile } from "../types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost/api/v1";

export interface APIError {
  detail: string;
}

function buildHeaders(token?: string, contentType = true): HeadersInit {
  const headers: Record<string, string> = {};
  if (contentType) {
    headers["Content-Type"] = "application/json";
  }
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }
  return headers;
}

async function parseResponse<T>(response: Response): Promise<T> {
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error((data as APIError).detail ?? "Request failed");
  }
  return data as T;
}

export async function login(username: string, password: string): Promise<TokenPair> {
  const response = await fetch(`${API_BASE}/auth/token/`, {
    method: "POST",
    headers: buildHeaders(),
    body: JSON.stringify({ username, password }),
  });
  return parseResponse<TokenPair>(response);
}

export async function refresh(refreshToken: string): Promise<{ access: string }> {
  const response = await fetch(`${API_BASE}/auth/token/refresh/`, {
    method: "POST",
    headers: buildHeaders(),
    body: JSON.stringify({ refresh: refreshToken }),
  });
  return parseResponse<{ access: string }>(response);
}

export async function fetchMe(accessToken: string): Promise<UserProfile> {
  const response = await fetch(`${API_BASE}/auth/users/me/`, {
    method: "GET",
    headers: buildHeaders(accessToken, false),
  });
  return parseResponse<UserProfile>(response);
}

export async function setupTOTP(accessToken: string): Promise<{ provisioning_uri: string; qr_uri: string }> {
  const response = await fetch(`${API_BASE}/auth/users/setup_totp/`, {
    method: "POST",
    headers: buildHeaders(accessToken),
    body: JSON.stringify({}),
  });
  return parseResponse<{ provisioning_uri: string; qr_uri: string }>(response);
}

export async function verifyTOTP(accessToken: string, code: string): Promise<{ detail: string }> {
  const response = await fetch(`${API_BASE}/auth/users/verify_totp/`, {
    method: "POST",
    headers: buildHeaders(accessToken),
    body: JSON.stringify({ code }),
  });
  return parseResponse<{ detail: string }>(response);
}
