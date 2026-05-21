import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiClient = {
  // Matches
  getLiveMatches: async () => {
    const response = await client.get('/api/matches/live');
    return response.data;
  },

  getUpcomingMatches: async () => {
    const response = await client.get('/api/matches/upcoming');
    return response.data;
  },

  getRecentMatches: async () => {
    const response = await client.get('/api/matches/recent');
    return response.data;
  },

  getMatchScorecard: async (matchId: string) => {
    const response = await client.get(`/api/matches/${matchId}/scorecard`);
    return response.data;
  },

  getMatchCommentary: async (matchId: string) => {
    const response = await client.get(`/api/matches/${matchId}/commentary`);
    return response.data;
  },

  // Players
  searchPlayers: async (playerName: string) => {
    const response = await client.get('/api/players/search', {
      params: { name: playerName },
    });
    return response.data;
  },

  getPlayerInfo: async (playerId: string) => {
    const response = await client.get(`/api/players/${playerId}`);
    return response.data;
  },

  getPlayerCareerStats: async (playerId: string) => {
    const response = await client.get(`/api/players/${playerId}/career`);
    return response.data;
  },

  getPlayerBattingStats: async (playerId: string) => {
    const response = await client.get(`/api/players/${playerId}/batting`);
    return response.data;
  },

  getPlayerBowlingStats: async (playerId: string) => {
    const response = await client.get(`/api/players/${playerId}/bowling`);
    return response.data;
  },

  // Analytics
  getPlayerPerformance: async (playerId: string) => {
    const response = await client.get(`/api/analytics/player/${playerId}/performance`);
    return response.data;
  },

  getTeamMomentum: async (teamName: string) => {
    const response = await client.get(`/api/analytics/team/${teamName}/momentum`);
    return response.data;
  },

  predictMatch: async (matchData: any) => {
    const response = await client.post('/api/analytics/match/predict', matchData);
    return response.data;
  },

  // AI Insights
  getMatchNarrative: async (matchId: string) => {
    const response = await client.get(`/api/insights/match/${matchId}/narrative`);
    return response.data;
  },

  getPlayerFormAnalysis: async (playerId: string) => {
    const response = await client.get(`/api/insights/player/${playerId}/form-analysis`);
    return response.data;
  },

  predictMatchWithReasoning: async (matchData: any) => {
    const response = await client.post('/api/insights/match/predict-with-reasoning', matchData);
    return response.data;
  },

  comparePlayers: async (player1Id: string, player2Id: string) => {
    const response = await client.post('/api/insights/players/compare', {
      player1_id: player1Id,
      player2_id: player2Id,
    });
    return response.data;
  },

  getMatchDeepInsights: async (matchId: string) => {
    const response = await client.get(`/api/insights/match/${matchId}/deep-insights`);
    return response.data;
  },
};
