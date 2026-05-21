/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    domains: ['api.cricapi.com', 'h.cricapi.com'],
  },
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig
