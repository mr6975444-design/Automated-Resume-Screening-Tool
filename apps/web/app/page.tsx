
"use client";

import { useState } from "react";

const API_URL = "http://127.0.0.1:8000";

type Candidate = {
  candidate: string;
  similarity: number;
  skill_coverage: number;
  final_score: number;
  matching_skills: string[];
  missing_skills: string[];
  rank: number;
};

export default function Home() {
  const [jobDescription, setJobDescription] = useState("");
  const [skills, setSkills] = useState("");
  const [jobId, setJobId] = useState("");
  const [files, setFiles] = useState<FileList | null>(null);
  const [results, setResults] = useState<Candidate[]>([]);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  async function createJob() {
    if (!jobDescription.trim() || !skills.trim()) {
      setMessage("Please enter the job description and required skills.");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      const params = new URLSearchParams({
        job_description: jobDescription,
        required_skills: skills,
      });

      const response = await fetch(
        `${API_URL}/job/create?${params.toString()}`,
        { method: "POST" }
      );

      const data = await response.json();

      if (!response.ok) throw new Error(data.detail || "Could not create job.");

      setJobId(data.job_id);
      setResults([]);
      setMessage("Job created successfully!");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  async function uploadResumes() {
    if (!jobId) {
      setMessage("Please create a job first.");
      return;
    }

    if (!files || files.length === 0) {
      setMessage("Please select at least one resume.");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      for (const file of Array.from(files)) {
        const formData = new FormData();
        formData.append("file", file);

        const response = await fetch(
          `${API_URL}/resume/upload/${jobId}`,
          { method: "POST", body: formData }
        );

        const data = await response.json();

        if (!response.ok) throw new Error(data.detail || `Could not upload ${file.name}.`);
      }

      setMessage("All selected resumes uploaded successfully!");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Upload failed.");
    } finally {
      setLoading(false);
    }
  }

  async function rankResumes() {
    if (!jobId) {
      setMessage("Please create a job first.");
      return;
    }

    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(`${API_URL}/rank/${jobId}`);
      const data = await response.json();

      if (!response.ok) throw new Error(data.detail || "Could not rank resumes.");

      setResults(data.results);
      setMessage(`Analysis complete. ${data.candidate_count} resume(s) processed.`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Ranking failed.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 px-6 py-10 text-white">
      <div className="mx-auto max-w-5xl">
        <header className="mb-10">
          <p className="mb-2 text-sm font-semibold uppercase tracking-widest text-cyan-400">
            AI-powered project prototype
          </p>
          <h1 className="text-4xl font-bold tracking-tight">
            Automated Resume Screening
          </h1>
          <p className="mt-3 text-slate-400">
            Compare sample resumes with a job description and explore matching skills.
          </p>
        </header>

        {message && (
          <div className="mb-6 rounded-lg border border-slate-700 bg-slate-900 p-4 text-sm">
            {message}
          </div>
        )}

        <section className="mb-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">1. Create a job</h2>

          <label className="mb-2 block text-sm text-slate-300">
            Job description
          </label>
          <textarea
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Enter the job description..."
            rows={5}
            className="mb-5 w-full rounded-lg border border-slate-700 bg-slate-950 p-3 outline-none focus:border-cyan-400"
          />

          <label className="mb-2 block text-sm text-slate-300">
            Required skills (comma-separated)
          </label>
          <input
            value={skills}
            onChange={(e) => setSkills(e.target.value)}
            placeholder="Python, SQL, Pandas, NumPy, Excel, Power BI"
            className="mb-5 w-full rounded-lg border border-slate-700 bg-slate-950 p-3 outline-none focus:border-cyan-400"
          />

          <button
            onClick={createJob}
            disabled={loading}
            className="rounded-lg bg-cyan-500 px-5 py-3 font-semibold text-slate-950 hover:bg-cyan-400 disabled:opacity-50"
          >
            Create Job
          </button>

          {jobId && (
            <p className="mt-4 break-all text-xs text-slate-400">
              Job ID: {jobId}
            </p>
          )}
        </section>

        <section className="mb-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">2. Upload resumes</h2>

          <input
            type="file"
            multiple
            accept=".txt,.pdf,.docx"
            onChange={(e) => setFiles(e.target.files)}
            className="mb-5 block w-full text-sm text-slate-300 file:mr-4 file:rounded-lg file:border-0 file:bg-slate-700 file:px-4 file:py-2 file:text-white"
          />

          <button
            onClick={uploadResumes}
            disabled={loading || !jobId}
            className="rounded-lg bg-cyan-500 px-5 py-3 font-semibold text-slate-950 hover:bg-cyan-400 disabled:opacity-50"
          >
            Upload Resumes
          </button>
        </section>

        <section className="mb-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">3. Analyze resumes</h2>

          <button
            onClick={rankResumes}
            disabled={loading || !jobId}
            className="rounded-lg bg-emerald-500 px-5 py-3 font-semibold text-slate-950 hover:bg-emerald-400 disabled:opacity-50"
          >
            Analyze and Rank
          </button>
        </section>

        {results.length > 0 && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="mb-5 text-xl font-semibold">4. Results</h2>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="p-3">Rank</th>
                    <th className="p-3">Resume</th>
                    <th className="p-3">Similarity</th>
                    <th className="p-3">Skill coverage</th>
                    <th className="p-3">Prototype score</th>
                  </tr>
                </thead>
                <tbody>
                  {results.map((candidate) => (
                    <tr key={candidate.candidate} className="border-b border-slate-800">
                      <td className="p-3">{candidate.rank}</td>
                      <td className="p-3">{candidate.candidate}</td>
                      <td className="p-3">{candidate.similarity}%</td>
                      <td className="p-3">{candidate.skill_coverage}%</td>
                      <td className="p-3 font-semibold text-cyan-400">
                        {candidate.final_score}%
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <h3 className="mb-3 mt-8 font-semibold">Skill comparison</h3>
            {results.map((candidate) => (
              <div key={candidate.candidate} className="mb-5 rounded-lg bg-slate-950 p-4">
                <h4 className="font-medium">{candidate.candidate}</h4>
                <p className="mt-3 text-sm text-emerald-400">
                  Matching: {candidate.matching_skills.join(", ") || "None"}
                </p>
                <p className="mt-2 text-sm text-amber-400">
                  Missing: {candidate.missing_skills.join(", ") || "None"}
                </p>
              </div>
            ))}
          </section>
        )}

        <footer className="mt-8 text-xs leading-6 text-slate-500">
          Educational prototype only. Similarity and skill scores are experimental
          text-matching indicators, not validated measures of candidate ability.
          Do not use these scores to make hiring decisions. Use fictional sample
          resumes rather than real applicants&apos; personal information.
        </footer>
      </div>
    </main>
  );
}
