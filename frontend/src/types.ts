export type UserRole =
  | "ADMIN"
  | "DOCTOR"
  | "NURSE"
  | "PHARMACIST"
  | "LAB_TECH"
  | "BILLING"
  | "RECEPTIONIST"
  | "AUDITOR";

export interface UserProfile {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: UserRole;
  mfa_enabled: boolean;
  must_rotate_password: boolean;
  is_active: boolean;
}

export interface TokenPair {
  access: string;
  refresh: string;
}
