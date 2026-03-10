import { Link } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

const MODULE_HINTS: Record<string, string[]> = {
  ADMIN: ["Users", "Audit Logs", "Global Settings"],
  DOCTOR: ["Patients", "Clinical Notes", "Prescriptions", "Lab Orders"],
  NURSE: ["Patients", "Appointments", "Vitals / Care Notes"],
  PHARMACIST: ["Prescriptions", "Medication Inventory"],
  LAB_TECH: ["Lab Orders", "Result Entry"],
  BILLING: ["Invoices", "Insurance Claims"],
  RECEPTIONIST: ["Patient Registration", "Appointments"],
  AUDITOR: ["Audit Logs", "Billing Reports", "Access Reports"],
};

export default function DashboardPage() {
  const { user, signOut } = useAuth();

  if (!user) return null;

  const modules = MODULE_HINTS[user.role] ?? [];

  return (
    <main className="page">
      <section className="card">
        <h1>Welcome, {user.first_name || user.username}</h1>
        <p>
          Role: <strong>{user.role}</strong>
        </p>
        <p>
          MFA Status: <strong>{user.mfa_enabled ? "Enabled" : "Not Verified"}</strong>
        </p>
        {!user.mfa_enabled && (
          <p>
            Your account is not fully protected. <Link to="/mfa/setup">Set up MFA now</Link>.
          </p>
        )}
        <h2>Assigned Modules</h2>
        <ul>
          {modules.map((moduleName) => (
            <li key={moduleName}>{moduleName}</li>
          ))}
        </ul>
        <button onClick={signOut} type="button">
          Sign out
        </button>
      </section>
    </main>
  );
}
