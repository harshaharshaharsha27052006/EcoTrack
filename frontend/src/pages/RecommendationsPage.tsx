import React, { useEffect, useState } from 'react';
import { AlertCircle, CheckCircle2, Loader2, Sparkles } from 'lucide-react';
import { recommendationsApi } from '../services/api';
import { useToast } from '../context/ToastContext';
import { EmptyState, ErrorState, LoadingState } from '../components/StateViews';
import type { Recommendation, RecommendationBatch } from '../types';

export const RecommendationsPage: React.FC = () => {
  const { showToast } = useToast();
  const [history, setHistory] = useState<RecommendationBatch[]>([]);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState('');
  const [statusNotice, setStatusNotice] = useState<string | null>(null);

  const loadHistory = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await recommendationsApi.history();
      setHistory(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load recommendations.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadHistory();
  }, []);

  const handleGenerate = async () => {
    setGenerating(true);
    setStatusNotice(null);
    try {
      const res = await recommendationsApi.generate();
      if (res.status === 'not_configured') {
        setStatusNotice(res.message);
        showToast('Groq API key is not configured yet.', 'info');
      } else if (res.status === 'generated') {
        showToast('Generated personalized AI recommendations via Groq!', 'success');
        await loadHistory();
      } else {
        setStatusNotice(res.message || 'Unable to generate recommendations.');
        showToast(res.message || 'Generation failed.', 'error');
      }
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'AI request failed.', 'error');
    } finally {
      setGenerating(false);
    }
  };

  if (loading) return <LoadingState message="Loading AI sustainability recommendations..." />;
  if (error) return <ErrorState message={error} onRetry={loadHistory} />;

  const latestBatch = history[0];

  const renderRecCard = (rec: Recommendation, idx: number) => (
    <div
      key={idx}
      className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs space-y-3"
    >
      <div className="flex items-center justify-between gap-2">
        <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-semibold capitalize text-emerald-700">
          {rec.category}
        </span>
        <span
          className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${
            rec.priority === 'High'
              ? 'bg-red-100 text-red-800'
              : rec.priority === 'Medium'
              ? 'bg-amber-100 text-amber-800'
              : 'bg-sky-100 text-sky-800'
          }`}
        >
          {rec.priority} Priority
        </span>
      </div>
      <h3 className="text-base font-bold text-slate-900">{rec.title}</h3>
      <p className="text-sm text-slate-600">{rec.description}</p>
      <div className="rounded-xl bg-slate-50 p-3 text-xs text-slate-700 space-y-1">
        <p>
          <strong>Why it matters:</strong> {rec.reason}
        </p>
        <p>
          <strong>Suggested action:</strong> {rec.suggested_action}
        </p>
        {rec.potential_impact && (
          <p className="text-emerald-700 font-medium">
            <strong>Potential impact:</strong> {rec.potential_impact}
          </p>
        )}
      </div>
    </div>
  );

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">AI Sustainability Coach</h1>
          <p className="text-sm text-slate-500">
            Personalized recommendations powered by Groq LLM using your actual activity &amp; budget data.
          </p>
        </div>
        <button
          onClick={handleGenerate}
          disabled={generating}
          className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-60 self-start"
        >
          {generating ? (
            <Loader2 className="w-4 h-4 animate-spin" />
          ) : (
            <Sparkles className="w-4 h-4" />
          )}
          Generate New Recommendations
        </button>
      </div>

      {statusNotice && (
        <div className="rounded-2xl border border-amber-200 bg-amber-50 p-4 flex items-start gap-3 text-sm text-amber-900">
          <AlertCircle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
          <div>
            <p className="font-semibold">Groq AI Configuration Notice</p>
            <p className="mt-0.5 text-amber-800">{statusNotice}</p>
          </div>
        </div>
      )}

      {!latestBatch ? (
        <EmptyState
          title="No AI recommendations generated yet"
          description="Click 'Generate New Recommendations' to analyze your transportation, food, energy, and budget data with Groq LLM."
        />
      ) : (
        <div className="space-y-6">
          <div className="flex items-center gap-2 text-xs text-slate-500">
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
            <span>
              Generated on {new Date(latestBatch.created_at).toLocaleString()} using{' '}
              <strong>{latestBatch.meta?.model || 'Groq LLM'}</strong>
            </span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {latestBatch.recommendations.map((rec, idx) => renderRecCard(rec, idx))}
          </div>

          {history.length > 1 && (
            <div className="pt-4 border-t border-slate-200">
              <h2 className="text-base font-semibold text-slate-900 mb-3">
                Previous Recommendation Batches ({history.length - 1})
              </h2>
              <div className="space-y-2">
                {history.slice(1).map((batch) => (
                  <div
                    key={batch.id}
                    className="rounded-xl border border-slate-200 bg-white px-4 py-3 text-xs flex items-center justify-between"
                  >
                    <span className="font-medium text-slate-700">
                      {new Date(batch.created_at).toLocaleString()} — {batch.recommendations.length} recommendations
                    </span>
                    <span className="text-slate-500">{batch.meta?.model}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
