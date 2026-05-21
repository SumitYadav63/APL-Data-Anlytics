"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { apiClient } from "@/lib/api-client";

interface MatchCardProps {
  match: any;
}

export function MatchCard({ match }: MatchCardProps) {
  const [showInsights, setShowInsights] = useState(false);
  const [insights, setInsights] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  
  const matchInfo = match.matchInfo || {};
  const matchScore = match.matchScore || {};
  
  const getStatusColor = (status: string) => {
    if (status?.toLowerCase().includes("live")) return "from-green-500 to-emerald-500";
    if (status?.toLowerCase().includes("complete")) return "from-blue-500 to-cyan-500";
    return "from-gray-500 to-slate-500";
  };

  const formatTeamScore = (teamScore: any) => {
    if (!teamScore) return "Yet to bat";
    return `${teamScore.inngs1?.runs || 0}/${teamScore.inngs1?.wickets || 0}`;
  };

  const loadInsights = async () => {
    if (insights) {
      setShowInsights(!showInsights);
      return;
    }
    
    setLoading(true);
    try {
      const data = await apiClient.getMatchDeepInsights(matchInfo.matchId);
      setInsights(data);
      setShowInsights(true);
    } catch (error) {
      console.error("Failed to load insights:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card className="glass-strong border-white/20 hover:border-white/40 transition-all duration-300 overflow-hidden group">
      {/* Animated Border Glow */}
      <div className="absolute inset-0 bg-gradient-to-r from-purple-500/0 via-blue-500/20 to-purple-500/0 opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
      
      <CardHeader className="relative">
        <div className="flex items-start justify-between">
          <div className="flex-1">
            <CardTitle className="text-white text-xl font-bold mb-2 flex items-center gap-3">
              {matchInfo.team1?.teamName || "Team 1"} 
              <span className="text-gray-400 text-lg">vs</span>
              {matchInfo.team2?.teamName || "Team 2"}
            </CardTitle>
            <div className="flex items-center gap-2 text-sm text-gray-300">
              <span className="flex items-center gap-1">
                📍 {matchInfo.venueInfo?.ground || "Venue"}
              </span>
              {matchInfo.venueInfo?.city && (
                <>
                  <span className="text-gray-600">•</span>
                  <span>{matchInfo.venueInfo.city}</span>
                </>
              )}
            </div>
            <p className="text-xs text-gray-400 mt-1">
              {matchInfo.matchDesc || matchInfo.seriesName || "Match"}
            </p>
          </div>
          <div className="relative">
            <div className={`absolute inset-0 bg-gradient-to-r ${getStatusColor(matchInfo.status)} rounded-xl blur-lg opacity-50 animate-pulse-glow`}></div>
            <Badge className={`relative bg-gradient-to-r ${getStatusColor(matchInfo.status)} text-white border-0 px-4 py-2 text-sm font-bold shadow-lg`}>
              {matchInfo.state || "Scheduled"}
            </Badge>
          </div>
        </div>
      </CardHeader>
      
      <CardContent className="relative space-y-4">
        {/* Teams Score */}
        <div className="grid grid-cols-2 gap-4">
          {/* Team 1 */}
          <div className="glass rounded-2xl p-4 border border-white/10 hover:border-purple-500/30 transition-all group/team">
            <div className="flex items-center gap-2 mb-2">
              <div className="w-2 h-2 bg-purple-400 rounded-full animate-pulse-glow"></div>
              <p className="text-white font-bold text-sm">{matchInfo.team1?.teamName || "Team 1"}</p>
            </div>
            <p className="text-4xl font-black bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
              {formatTeamScore(matchScore.team1Score)}
            </p>
            {matchScore.team1Score?.inngs1?.overs && (
              <p className="text-sm text-gray-400 mt-1">
                ({matchScore.team1Score.inngs1.overs} overs)
              </p>
            )}
          </div>

          {/* Team 2 */}
          <div className="glass rounded-2xl p-4 border border-white/10 hover:border-blue-500/30 transition-all group/team">
            <div className="flex items-center gap-2 mb-2">
              <div className="w-2 h-2 bg-blue-400 rounded-full animate-pulse-glow"></div>
              <p className="text-white font-bold text-sm">{matchInfo.team2?.teamName || "Team 2"}</p>
            </div>
            <p className="text-4xl font-black bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
              {formatTeamScore(matchScore.team2Score)}
            </p>
            {matchScore.team2Score?.inngs1?.overs && (
              <p className="text-sm text-gray-400 mt-1">
                ({matchScore.team2Score.inngs1.overs} overs)
              </p>
            )}
          </div>
        </div>

        {/* Match Status */}
        {matchInfo.status && (
          <div className="glass rounded-xl p-3 border border-blue-500/30">
            <p className="text-sm text-blue-300 font-medium">{matchInfo.status}</p>
          </div>
        )}

        {/* AI Insights Button */}
        <button
          onClick={loadInsights}
          disabled={loading}
          className="w-full relative overflow-hidden rounded-2xl p-5 transition-all duration-300 group/btn"
        >
          <div className="absolute inset-0 bg-gradient-to-r from-purple-600/20 via-blue-600/20 to-pink-600/20 group-hover/btn:from-purple-600/30 group-hover/btn:via-blue-600/30 group-hover/btn:to-pink-600/30 transition-all"></div>
          <div className="absolute inset-0 shimmer opacity-0 group-hover/btn:opacity-100"></div>
          <div className="relative flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="relative">
                <div className="absolute inset-0 bg-gradient-to-r from-purple-500 to-blue-500 rounded-xl blur-lg opacity-50 animate-pulse-glow"></div>
                <div className="relative text-4xl">🤖</div>
              </div>
              <div className="text-left">
                <p className="text-lg font-bold text-white mb-1">
                  {loading ? "Analyzing..." : showInsights ? "Hide AI Insights" : "View AI Insights"}
                </p>
                <p className="text-xs text-gray-400">
                  Deep analysis • Player stats • Predictions
                </p>
              </div>
            </div>
            <div className="text-3xl text-purple-300 group-hover/btn:scale-110 transition-transform">
              {showInsights ? "▲" : "▼"}
            </div>
          </div>
        </button>

        {/* Expanded AI Insights */}
        {showInsights && insights && (
          <div className="space-y-4 animate-slide-up">
            {/* Match Summary */}
            <div className="relative overflow-hidden rounded-2xl">
              <div className="absolute inset-0 bg-gradient-to-br from-purple-600/20 to-blue-600/20"></div>
              <div className="relative glass-strong p-5 border border-purple-500/30">
                <div className="flex items-start gap-3 mb-3">
                  <span className="text-2xl">📊</span>
                  <h4 className="text-sm font-bold text-purple-300 uppercase tracking-wide">AI Analysis</h4>
                </div>
                <p className="text-sm text-gray-200 leading-relaxed">
                  {insights.insights?.match_summary}
                </p>
              </div>
            </div>

            {/* Key Players */}
            {insights.insights?.key_players?.length > 0 && (
              <div className="glass-strong rounded-2xl p-5 border border-yellow-500/30">
                <div className="flex items-center gap-2 mb-4">
                  <span className="text-2xl">⭐</span>
                  <h4 className="text-sm font-bold text-yellow-300 uppercase tracking-wide">Key Players</h4>
                </div>
                <div className="space-y-3">
                  {insights.insights.key_players.map((player: any, idx: number) => (
                    <div key={idx} className="glass rounded-xl p-3 border border-white/10 hover:border-yellow-500/30 transition-all group/player">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center gap-3">
                          <div className="w-10 h-10 bg-gradient-to-br from-yellow-500 to-orange-500 rounded-full flex items-center justify-center text-white font-bold">
                            {player.name.charAt(0)}
                          </div>
                          <div>
                            <p className="text-sm font-bold text-white">{player.name}</p>
                            <p className="text-xs text-gray-400">{player.role}</p>
                          </div>
                        </div>
                        <div className="text-right">
                          <p className="text-xs text-green-400 font-mono">{player.performance}</p>
                          <p className={`text-xs font-bold ${player.impact === 'High' ? 'text-red-400' : 'text-yellow-400'}`}>
                            {player.impact} Impact
                          </p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Tactical & Prediction */}
            <div className="grid md:grid-cols-2 gap-4">
              {insights.insights?.tactical_analysis && (
                <div className="glass-strong rounded-2xl p-4 border border-orange-500/30">
                  <div className="flex items-center gap-2 mb-3">
                    <span className="text-xl">🎯</span>
                    <h4 className="text-xs font-bold text-orange-300 uppercase">Tactical</h4>
                  </div>
                  <p className="text-sm text-gray-200 leading-relaxed">
                    {insights.insights.tactical_analysis}
                  </p>
                </div>
              )}
              {insights.insights?.prediction && (
                <div className="glass-strong rounded-2xl p-4 border border-green-500/30">
                  <div className="flex items-center gap-2 mb-3">
                    <span className="text-xl">🔮</span>
                    <h4 className="text-xs font-bold text-green-300 uppercase">Prediction</h4>
                  </div>
                  <p className="text-sm text-gray-200 leading-relaxed">
                    {insights.insights.prediction}
                  </p>
                </div>
              )}
            </div>

            {/* Performance Stats */}
            {(insights.batting_performances?.length > 0 || insights.bowling_performances?.length > 0) && (
              <div className="grid md:grid-cols-2 gap-4">
                {insights.batting_performances?.length > 0 && (
                  <div className="glass-strong rounded-2xl p-4 border border-blue-500/30">
                    <div className="flex items-center gap-2 mb-3">
                      <span className="text-xl">🏏</span>
                      <h4 className="text-xs font-bold text-blue-300 uppercase">Top Batting</h4>
                    </div>
                    <div className="space-y-2">
                      {insights.batting_performances.slice(0, 3).map((bat: any, idx: number) => (
                        <div key={idx} className="flex items-center justify-between text-xs">
                          <span className="text-gray-300 truncate flex-1">{bat.name}</span>
                          <span className="text-blue-400 font-mono ml-2">
                            {bat.runs}({bat.balls}) SR:{bat.strike_rate.toFixed(0)}
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
                {insights.bowling_performances?.length > 0 && (
                  <div className="glass-strong rounded-2xl p-4 border border-red-500/30">
                    <div className="flex items-center gap-2 mb-3">
                      <span className="text-xl">⚡</span>
                      <h4 className="text-xs font-bold text-red-300 uppercase">Top Bowling</h4>
                    </div>
                    <div className="space-y-2">
                      {insights.bowling_performances.slice(0, 3).map((bowl: any, idx: number) => (
                        <div key={idx} className="flex items-center justify-between text-xs">
                          <span className="text-gray-300 truncate flex-1">{bowl.name}</span>
                          <span className="text-red-400 font-mono ml-2">
                            {bowl.wickets}/{bowl.runs} Eco:{bowl.economy.toFixed(1)}
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
