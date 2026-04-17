# Workspace

## Overview

pnpm workspace monorepo using TypeScript. Each package manages its own dependencies. Also includes a Django/Python backend.

## Stack

- **Monorepo tool**: pnpm workspaces
- **Node.js version**: 24
- **Package manager**: pnpm
- **TypeScript version**: 5.9
- **API framework**: Express 5 (Node), Django 5.2 + DRF (Python)
- **Database**: PostgreSQL + Drizzle ORM (Node), SQLite (Django dev)
- **Validation**: Zod (`zod/v4`), `drizzle-zod`
- **API codegen**: Orval (from OpenAPI spec)
- **Build**: esbuild (CJS bundle)
- **ML**: scikit-learn, pandas

## Key Commands

- `pnpm run typecheck` — full typecheck across all packages
- `pnpm run build` — typecheck + build all packages
- `pnpm --filter @workspace/api-spec run codegen` — regenerate API hooks and Zod schemas from OpenAPI spec
- `pnpm --filter @workspace/db run push` — push DB schema changes (dev only)
- `pnpm --filter @workspace/api-server run dev` — run Node API server locally

## Django Backend (`backend/`)

- **Project**: `backend` (Django 5.2)
- **App**: `api`
- **Port**: 8000
- **Packages**: django, djangorestframework, scikit-learn, pandas

### Models
- `Farm` — farm profile with location and area
- `SoilRecord` — soil metrics (pH, NPK, moisture) per farm
- `WeatherRecord` — weather data (temp, humidity, rainfall, wind) per farm
- `CropRecord` — crop details and growth stage per farm
- `Recommendation` — ML-generated recommendations per farm/crop

### Endpoints
- `POST /api/predict-timing/` — predicts planting/harvest timing (early/optimal/late) from weather+soil inputs using a RandomForest model

### Management
- `cd backend && python3 manage.py makemigrations` — create new migrations
- `cd backend && python3 manage.py migrate` — apply migrations
- `cd backend && python3 manage.py runserver 0.0.0.0:8000` — run dev server

See the `pnpm-workspace` skill for workspace structure, TypeScript setup, and package details.
