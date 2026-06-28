import Link from "next/link";
import { Button } from "@/components/ui/button";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center px-6">
      <div className="mx-auto max-w-2xl text-center">
        <p className="mb-4 text-sm font-medium uppercase tracking-widest text-[var(--muted-foreground)]">
          naledi-northstar
        </p>
        <h1 className="text-balance text-4xl font-bold tracking-tight sm:text-6xl">
          The AI brain for your agency
        </h1>
        <p className="mt-6 text-balance text-lg text-[var(--muted-foreground)]">
          Upload campaigns, briefs, and brand guides. Ask grounded questions, run
          multi-agent strategy workflows, and generate client-ready decks — all from
          one place.
        </p>
        <div className="mt-10 flex items-center justify-center gap-4">
          <Button asChild size="lg">
            <Link href="/signup">Get started</Link>
          </Button>
          <Button asChild size="lg" variant="outline">
            <Link href="/login">Log in</Link>
          </Button>
        </div>
      </div>
    </main>
  );
}
