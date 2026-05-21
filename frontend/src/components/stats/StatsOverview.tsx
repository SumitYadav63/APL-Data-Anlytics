"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export function StatsOverview() {
  const stats = [
    {
      label: "Matches Analyzed",
      value: "1,234",
      change: "+12%",
      positive: true,
    },
    {
      label: "Players Tracked",
      value: "5,678",
      change: "+8%",
      positive: true,
    },
    {
      label: "Predictions Made",
      value: "892",
      change: "+15%",
      positive: true,
    },
    {
      label: "Accuracy Rate",
      value: "78.5%",
      change: "+2.3%",
      positive: true,
    },
  ];

  return (
    <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
      {stats.map((stat, idx) => (
        <Card
          key={idx}
          className="bg-white/10 backdrop-blur-lg border-white/20"
        >
          <CardHeader>
            <CardTitle className="text-sm text-gray-400">{stat.label}</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex items-end justify-between">
              <p className="text-3xl font-bold text-white">{stat.value}</p>
              <span
                className={`text-sm font-medium ${
                  stat.positive ? "text-green-400" : "text-red-400"
                }`}
              >
                {stat.change}
              </span>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
