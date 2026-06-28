import { AuthForm } from "@/components/auth-form";
import { signUp } from "@/app/auth/actions";

export default function SignupPage() {
  return (
    <main className="flex min-h-screen items-center justify-center px-6">
      <AuthForm mode="signup" action={signUp} />
    </main>
  );
}
