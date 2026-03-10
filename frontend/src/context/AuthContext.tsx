import { createContext, useContext, useEffect, useMemo, useState } from "react";

import { fetchMe, login, refresh, verifyTOTP } from "../services/api";
import { TokenPair, UserProfile } from "../types";

interface AuthContextShape {
  user: UserProfile | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  signIn: (username: string, password: string) => Promise<void>;
  signOut: () => void;
  ensureFreshAccessToken: () => Promise<string | null>;
  submitMFA: (code: string) => Promise<void>;
}

const AuthContext = createContext<AuthContextShape | null>(null);

const STORAGE_ACCESS = "hms_access_token";
const STORAGE_REFRESH = "hms_refresh_token";

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [accessToken, setAccessToken] = useState<string | null>(localStorage.getItem(STORAGE_ACCESS));
  const [isLoading, setIsLoading] = useState(true);

  const refreshToken = localStorage.getItem(STORAGE_REFRESH);

  useEffect(() => {
    void bootstrapSession();
  }, []);

  async function bootstrapSession() {
    if (!accessToken) {
      setIsLoading(false);
      return;
    }
    try {
      const profile = await fetchMe(accessToken);
      setUser(profile);
    } catch {
      localStorage.removeItem(STORAGE_ACCESS);
      localStorage.removeItem(STORAGE_REFRESH);
      setAccessToken(null);
      setUser(null);
    } finally {
      setIsLoading(false);
    }
  }

  function persistTokens(tokens: TokenPair) {
    localStorage.setItem(STORAGE_ACCESS, tokens.access);
    localStorage.setItem(STORAGE_REFRESH, tokens.refresh);
    setAccessToken(tokens.access);
  }

  async function signIn(username: string, password: string) {
    const tokens = await login(username, password);
    persistTokens(tokens);
    const profile = await fetchMe(tokens.access);
    setUser(profile);
  }

  function signOut() {
    localStorage.removeItem(STORAGE_ACCESS);
    localStorage.removeItem(STORAGE_REFRESH);
    setAccessToken(null);
    setUser(null);
  }

  async function ensureFreshAccessToken(): Promise<string | null> {
    if (accessToken) {
      return accessToken;
    }
    if (!refreshToken) {
      return null;
    }
    try {
      const next = await refresh(refreshToken);
      localStorage.setItem(STORAGE_ACCESS, next.access);
      setAccessToken(next.access);
      return next.access;
    } catch {
      signOut();
      return null;
    }
  }

  async function submitMFA(code: string) {
    const token = await ensureFreshAccessToken();
    if (!token) {
      throw new Error("Not authenticated");
    }
    await verifyTOTP(token, code);
    const profile = await fetchMe(token);
    setUser(profile);
  }

  const value = useMemo<AuthContextShape>(
    () => ({
      user,
      accessToken,
      isAuthenticated: Boolean(user && accessToken),
      isLoading,
      signIn,
      signOut,
      ensureFreshAccessToken,
      submitMFA,
    }),
    [user, accessToken, isLoading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used inside AuthProvider");
  }
  return context;
}
