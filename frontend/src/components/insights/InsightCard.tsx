"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { getConfidenceColor } from "@/lib/utils";

interface InsightCardProps {
  title: string;
  type: "prediction" | "analysis" | "narrative" | "recommendation";
  content: string;
  confidence: number;
}

export function InsightCard({ title, type, content, confidence }: InsightCardProps) {
  const getTypeIcon = () => {
    switch (type) {
      case "prediction":
        return "🎯";
      case "analysis":
        return "📊";
      case "narrative":
        return "📝";
      case "recommendation":
        return "💡";
      default:
        return "🤖";
    }
  };

  const getTypeColor = () => {
    switch (type) {
      case "prediction":
        return "from-purple-500/20 to-pink-500/20 border-purple-500/30";
      case "analysis":
        return "from-blue-500/20 to-cyan-500/20 border-blue-500/30";
      case "narrative":
        return "from-green-500/20 to-emerald-500/20 border-green-500/30";
      case "recommendation":
        return "from-yellow-500/20 to-orange-500/20 border-yellow-500/30";
      default:
        return "from-gray-500/20 to-slate-500/20 border-gray-500/30";
    }
  };

  return (
    <Card className={`bg-gradient-to-br ${getTypeColor()} backdrop-blur-lg border`}>
      <CardHeader>
        <CardTitle className="text-white flex items-center gap-2">
          <span className="text-2xl">{getTypeIcon()}</span>
          {title}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <p className="text-gray-200 leading-relaxed">{content}</p>
        {confidence > 0 && (
          <div className="mt-4 pt-4 border-t border-white/10">
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-400">Confidence</span>
              <span className={`text-sm font-bold ${getConfidenceColor(confidence * 100)}`}>
                {(confidence * 100).toFixed(0)}%
              </span>
            </div>
            <div className="w-full bg-white/10 rounded-full h-2 mt-2">
              <div
                className={`h-2 rounded-full ${
                  confidence >= 0.8
                    ? "bg-green-500"
                    : confidence >= 0.6
                    ? "bg-yellow-500"
                    : "bg-red-500"
                }`}
                style={{ width: `${confidence * 100}%` }}
              />
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
