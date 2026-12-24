import { useEffect, useState } from "react";

export default function App() {
  const [domains, setDomains] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/api/domains")
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(r.status))))
      .then(setDomains)
      .catch(() => setError("Can't reach the backend. Start it on port 8000, then reload."));
  }, []);

  return (
    <main className="mx-auto max-w-2xl p-6">
      <h1 className="text-3xl font-bold">PressurePro AI</h1>
      <p className="mt-1">Train under pressure. Perform with confidence.</p>
      {error && <p role="alert" className="mt-6 text-red-700">{error}</p>}
      {!error && !domains && <p className="mt-6">Loading domains…</p>}
      <ul className="mt-6 divide-y">
        {domains?.map((d) => <li key={d.key} className="py-3">{d.name}</li>)}
      </ul>
    </main>
  );
}
