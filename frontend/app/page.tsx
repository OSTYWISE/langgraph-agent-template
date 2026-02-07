import { getApiBaseUrl } from "@/lib/env";

export default function HomePage() {
  return (
    <main className="mx-auto flex min-h-screen max-w-4xl flex-col justify-center px-6 py-16">
      <p className="mb-4 inline-flex w-fit rounded-full bg-blue-100 px-3 py-1 text-sm font-semibold text-blue-700">
        MVP Starter
      </p>
      <h1 className="mb-4 text-4xl font-bold tracking-tight">Pet Project Template</h1>
      <p className="mb-8 text-lg text-slate-700">
        This frontend is wired to call backend APIs at:
        <span className="ml-2 rounded bg-slate-200 px-2 py-1 font-mono text-sm">{getApiBaseUrl()}</span>
      </p>
      <ul className="space-y-3 rounded-2xl bg-white/80 p-6 shadow-sm ring-1 ring-slate-200 backdrop-blur">
        <li>Next.js + TypeScript + Tailwind</li>
        <li>TanStack Query provider ready</li>
        <li>Zod + React Hook Form dependencies installed</li>
        <li>Vitest + Playwright scaffolding included</li>
      </ul>
    </main>
  );
}
