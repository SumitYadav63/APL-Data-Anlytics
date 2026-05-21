"use client";

import { useState, useEffect } from "react";
import { MatchCard } from "@/components/matches/MatchCard";
import { apiClient } from "@/lib/api-client";

export default function Home() {
  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadMatches();
    const interval = setInterval(loadMatches, 30000);
    return () => clearInterval(interval);
  }, []);

  const loadMatches = async () => {
    try {
      const data = await apiClient.getLiveMatches();
      const allMatches = data.typeMatches || [];
      const extractedMatches = allMatches.flatMap((type: any) => 
        type.seriesMatches?.flatMap((series: any) => 
          series.seriesAdWrapper?.matches || []
        ) || []
      );
      setMatches(extractedMatches);
    } catch (error) {
      console.error("Failed to load matches:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-950 via-blue-950 to-purple-950 relative overflow-hidden">
      {/* Animated Background Elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 w-72 h-72 bg-purple-500/20 rounded-full blur-3xl animate-float"></div>
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-blue-500/20 rounded-full blur-3xl animate-float" style={{animationDelay: '1s'}}></div>
        <div className="absolute top-1/2 left-1/2 w-64 h-64 bg-pink-500/10 rounded-full blur-3xl animate-float" style={{animationDelay: '2s'}}></div>
      </div>

      {/* Header */}
      <header className="glass-strong sticky top-0 z-50 border-b border-white/10 shadow-2xl">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4 animate-slide-up">
              <div className="relative">
                <div className="absolute inset-0 bg-gradient-to-r from-purple-500 to-blue-500 rounded-2xl blur-xl opacity-50 animate-pulse-glow"></div>
                <div className="relative bg-gradient-to-br from-purple-600 to-blue-600 p-3 rounded-2xl shadow-2xl">
                  <span className="text-3xl">🏏</span>
                </div>
              </div>
              <div>
                <h1 className="text-4xl font-black text-white flex items-center gap-3">
                  Cricket Intelligence
                  <span className="text-xs font-normal px-3 py-1 bg-gradient-to-r from-purple-500/20 to-blue-500/20 border border-purple-500/30 rounded-full text-purple-300">
                    AI Powered
                  </span>
                </h1>
                <p className="text-sm text-gray-300 mt-1 flex items-center gap-2">
                  <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse-glow"></span>
                  Real-time insights with advanced AI analysis
                </p>
              </div>
            </div>
            <div className="flex items-center gap-4 animate-slide-up" style={{animationDelay: '0.2s'}}>
              <div className="glass px-6 py-3 rounded-2xl border border-green-500/30 shadow-lg hover-lift">
                <div className="flex items-center gap-3">
                  <div className="relative">
                    <div className="w-3 h-3 bg-green-400 rounded-full animate-pulse-glow"></div>
                    <div className="absolute inset-0 bg-green-400 rounded-full animate-ping opacity-75"></div>
                  </div>
                  <div>
                    <p className="text-green-400 text-sm font-bold">{matches.length} LIVE</p>
                    <p className="text-xs text-gray-400">Matches</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="container mx-auto px-4 py-8 relative z-10">
        {/* Hero Banner */}
        <div className="mb-8 animate-slide-up" style={{animationDelay: '0.3s'}}>
          <div className="relative overflow-hidden rounded-3xl">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-600/20 via-blue-600/20 to-pink-600/20 shimmer"></div>
            <div className="glass-strong p-8 border-2 border-white/10 shadow-2xl">
              <div className="flex items-start gap-4">
                <div className="text-5xl animate-float">💡</div>
                <div className="flex-1">
                  <h3 className="text-2xl font-bold text-white mb-2 flex items-center gap-3">
                    AI-Powered Match Intelligence
                    <span className="px-3 py-1 bg-gradient-to-r from-yellow-500/20 to-orange-500/20 border border-yellow-500/30 rounded-full text-xs text-yellow-300">
                      NEW
                    </span>
                  </h3>
                  <p className="text-gray-300 leading-relaxed">
                    Experience cricket like never before. Our advanced AI analyzes player stats, tactical patterns, and match dynamics in real-time to deliver deep insights you won't find anywhere else.
                  </p>
                  <div className="flex gap-3 mt-4">
                    <div className="flex items-center gap-2 text-sm text-purple-300">
                      <span className="w-2 h-2 bg-purple-400 rounded-full"></span>
                      Player Analysis
                    </div>
                    <div className="flex items-center gap-2 text-sm text-blue-300">
                      <span className="w-2 h-2 bg-blue-400 rounded-full"></span>
                      Tactical Insights
                    </div>
                    <div className="flex items-center gap-2 text-sm text-green-300">
                      <span className="w-2 h-2 bg-green-400 rounded-full"></span>
                      Live Predictions
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Matches Grid */}
        <div className="space-y-6">
          {loading ? (
            <div className="text-center py-20 animate-slide-up">
              <div className="relative inline-block">
                <div className="absolute inset-0 bg-gradient-to-r from-purple-500 to-blue-500 rounded-full blur-xl opacity-50 animate-pulse-glow"></div>
                <div className="relative w-16 h-16 border-4 border-purple-500 border-t-transparent rounded-full animate-spin"></div>
              </div>
              <p className="text-white mt-6 text-lg font-medium">Loading live matches...</p>
              <p className="text-gray-400 text-sm mt-2">Fetching real-time data</p>
            </div>
          ) : matches.length > 0 ? (
            matches.map((match: any, idx: number) => (
              <div 
                key={match.matchInfo?.matchId || idx}
                className="animate-slide-up hover-lift"
                style={{animationDelay: `${0.1 * idx}s`}}
              >
                <MatchCard match={match} />
              </div>
            ))
          ) : (
            <div className="text-center py-20 animate-slide-up">
              <div className="glass-strong rounded-3xl p-12 border-2 border-white/10 max-w-2xl mx-auto">
                <div className="text-8xl mb-6 animate-float">🏏</div>
                <h3 className="text-2xl font-bold text-white mb-3">No Live Matches</h3>
                <p className="text-gray-400 mb-6">
                  There are no live cricket matches at the moment. Check back soon for exciting action!
                </p>
                <div className="flex justify-center gap-3">
                  <button 
                    onClick={loadMatches}
                    className="px-6 py-3 bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-500 hover:to-blue-500 text-white rounded-xl font-medium transition-all shadow-lg hover:shadow-xl"
                  >
                    Refresh
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Footer */}
      <footer className="glass-strong border-t border-white/10 mt-20 relative z-10">
        <div className="container mx-auto px-4 py-8">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-purple-600 to-blue-600 rounded-xl flex items-center justify-center">
                <span className="text-xl">🏏</span>
              </div>
              <div>
                <p className="text-white font-medium">Cricket Intelligence</p>
                <p className="text-xs text-gray-400">Powered by AI</p>
              </div>
            </div>
            <div className="flex items-center gap-6 text-sm text-gray-400">
              <span className="flex items-center gap-2">
                <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse-glow"></span>
                Cricbuzz API
              </span>
              <span className="flex items-center gap-2">
                <span className="w-2 h-2 bg-purple-400 rounded-full animate-pulse-glow"></span>
                DeepSeek AI
              </span>
            </div>
          </div>
        </div>
      </footer>
    </main>
  );
}
