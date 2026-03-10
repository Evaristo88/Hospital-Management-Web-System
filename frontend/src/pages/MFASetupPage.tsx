import { useState } from "react";
import { Link } from "react-router-dom";

import { useAuth } from "../context/AuthContext";
import { setupTOTP } from "../services/api";

export default function MFASetupPage() {
  const { ensureFreshAccessToken } = useAuth();
  const [uri, setUri] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function generate() {
    setBusy(true);
    setError("");
    try {
      const token = await ensureFreshAccessToken();
      if (!token) {
        throw new Error("Please sign in again.");
      }
      const response = await setupTOTP(token);
      setUri(response.provisioning_uri);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="page">
      <section className="card">
        <h1>MFA Setup</h1>
        <p>Generate a TOTP secret and enroll it in your authenticator app.</p>
        <button type="button" onClick={generate} disabled={busy}>
          {busy ? "Generating…" : "Generate TOTP Secret"}
        </button>
        {uri && (
          <>
            <h2>Provisioning URI</h2>
            <p className="mono">{uri}</p>
            <p>
              Copy the URI into an authenticator app or convert this URI into a QR image in a trusted tool.
            </p>
            <Link to="/mfa/verify">Continue to verify MFA</Link>
          </>
        )}
        {error && <p className="error">{error}</p>}
      </section>
    </main>
  );
}
