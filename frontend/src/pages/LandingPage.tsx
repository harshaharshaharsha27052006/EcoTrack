import React from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  Award,
  BarChart3,
  Car,
  Leaf,
  ShieldCheck,
  Sparkles,
  Utensils,
  Zap,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const LandingPage: React.FC = () => {
  const { user } = useAuth();

  return (
    <div className="min-h-screen bg-white text-slate-900">
      {/* Header */}
      <header className="border-b border-slate-200 bg-white/95 backdrop-blur-xs sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-600 text-white">
              <Leaf className="w-5 h-5" />
            </div>
            <span className="text-xl font-bold tracking-tight">EcoTrack</span>
          </div>
          <div className="flex items-center gap-3">
            {user ? (
              <Link
                to="/dashboard"
                className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-4 py-2 text-sm font-semibold text-white hover:bg-emerald-700"
              >
                Go to Dashboard
                <ArrowRight className="w-4 h-4" />
              </Link>
            ) : (
              <>
                <Link
                  to="/login"
                  className="rounded-xl px-4 py-2 text-sm font-semibold text-slate-700 hover:bg-slate-100"
                >
                  Sign In
                </Link>
                <Link
                  to="/register"
                  className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-600 px-4 py-2 text-sm font-semibold text-white hover:bg-emerald-700"
                >
                  Get Started
                  <ArrowRight className="w-4 h-4" />
                </Link>
              </>
            )}
          </div>
        </div>
      </header>

      {/* Hero */}
      <section className="py-16 sm:py-24 bg-slate-50 border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <span className="inline-flex items-center gap-1.5 rounded-full bg-emerald-100 px-3 py-1 text-xs font-semibold text-emerald-800">
              <Sparkles className="w-3.5 h-3.5" />
              AI-Powered Carbon Intelligence
            </span>
            <h1 className="mt-5 text-4xl sm:text-5xl font-bold tracking-tight text-slate-900 leading-tight">
              Measure, Understand, and Reduce Your Daily Carbon Footprint.
            </h1>
            <p className="mt-5 text-lg text-slate-600 leading-relaxed">
              EcoTrack combines deterministic emission calculations grounded in documented Indian and international factors with Groq AI sustainability coaching, carbon budgets, and achievement tracking.
            </p>
            <div className="mt-8 flex flex-wrap gap-4">
              <Link
                to={user ? '/dashboard' : '/register'}
                className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-6 py-3 text-sm font-semibold text-white shadow-sm hover:bg-emerald-700"
              >
                Start Tracking Free
                <ArrowRight className="w-4 h-4" />
              </Link>
              <Link
                to="/login"
                className="inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-white px-6 py-3 text-sm font-semibold text-slate-700 hover:bg-slate-50"
              >
                Sign In to Account
              </Link>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
              <Car className="w-8 h-8 text-emerald-600 mb-3" />
              <h3 className="font-semibold text-slate-900">Transportation</h3>
              <p className="mt-1 text-sm text-slate-500">
                Track car, two-wheeler, bus, metro, train, flight, cycling, and walking.
              </p>
            </div>
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
              <Utensils className="w-8 h-8 text-sky-600 mb-3" />
              <h3 className="font-semibold text-slate-900">Food Habits</h3>
              <p className="mt-1 text-sm text-slate-500">
                Monitor vegetarian, vegan, dairy, poultry, fish, and red meat meals.
              </p>
            </div>
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
              <Zap className="w-8 h-8 text-amber-600 mb-3" />
              <h3 className="font-semibold text-slate-900">Household Energy</h3>
              <p className="mt-1 text-sm text-slate-500">
                Log grid electricity (CEA India factor), LPG cylinders, and piped gas.
              </p>
            </div>
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
              <Award className="w-8 h-8 text-emerald-700 mb-3" />
              <h3 className="font-semibold text-slate-900">Budgets &amp; Badges</h3>
              <p className="mt-1 text-sm text-slate-500">
                Set daily, weekly, and monthly CO₂e budgets and unlock 8 eco-badges.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Capabilities */}
      <section className="py-16 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center max-w-2xl mx-auto">
          <h2 className="text-2xl sm:text-3xl font-bold text-slate-900">
            Built for Scientific Accuracy &amp; Actionable Insights
          </h2>
          <p className="mt-3 text-slate-600">
            Every emission calculation is deterministic, auditable, and persisted securely.
          </p>
        </div>

        <div className="mt-12 grid md:grid-cols-3 gap-6">
          <div className="rounded-2xl border border-slate-200 p-6">
            <BarChart3 className="w-7 h-7 text-emerald-600 mb-3" />
            <h3 className="font-semibold text-slate-900">Interactive Analytics</h3>
            <p className="mt-2 text-sm text-slate-600">
              Explore daily and weekly CO₂e trends, category breakdowns, and period-over-period comparisons.
            </p>
          </div>
          <div className="rounded-2xl border border-slate-200 p-6">
            <Sparkles className="w-7 h-7 text-emerald-600 mb-3" />
            <h3 className="font-semibold text-slate-900">Groq AI Eco-Coach</h3>
            <p className="mt-2 text-sm text-slate-600">
              Receive personalized, data-backed sustainability recommendations prioritized by your highest emission drivers.
            </p>
          </div>
          <div className="rounded-2xl border border-slate-200 p-6">
            <ShieldCheck className="w-7 h-7 text-emerald-600 mb-3" />
            <h3 className="font-semibold text-slate-900">External Verification</h3>
            <p className="mt-2 text-sm text-slate-600">
              Cross-check supported electricity, vehicle, and flight estimates with the Carbon Interface API v1.
            </p>
          </div>
        </div>
      </section>
    </div>
  );
};
