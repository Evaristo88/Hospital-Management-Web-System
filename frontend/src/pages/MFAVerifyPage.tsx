import { FormEvent, useState } from "react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

export default function MFAVerifyPage() {
  const { submitMFA } = useAuth();
  const navigate = useNavigate();
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError("");
    setMessage("");
    try {
      await submitMFA(code.trim());
      setMessage("MFA verification complete. Redirecting to dashboard…");
      setTimeout(() => navigate("/"), 900);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="page">
      <section className="card">
        <h1>Verify MFA</h1>
        <p>Enter the current code from your authenticator app.</p>
        <form onSubmit={onSubmit} className="form">
          <label>
            TOTP Code
            <input value={code} onChange={(event) => setCode(event.target.value)} required maxLength={8} />
          </label>
          {error && <p className="error">{error}</p>}
          {message && <p className="ok">{message}</p>}
          <button type="submit" disabled={busy}>
            {busy ? "Verifying…" : "Verify"}
          </button>
        </form>
      </section>
    </main>
  );
}
