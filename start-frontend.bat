@echo off
echo =========================================
echo Cricket Intelligence Platform - Frontend
echo =========================================
echo.

cd frontend

if not exist node_modules (
    echo Installing dependencies...
    npm install
)

if not exist .env.local (
    echo Creating .env.local from example...
    copy .env.local.example .env.local
    echo.
    echo IMPORTANT: Edit frontend\.env.local and set NEXT_PUBLIC_API_URL
    echo.
)

echo.
echo Starting Next.js development server...
echo Frontend will be available at: http://localhost:3000
echo.

npm run dev
