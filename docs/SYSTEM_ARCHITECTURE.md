# System Architecture
React/Vite browser client -> Express REST API -> MongoDB. Express calls the private FastAPI service for text classification. The AI service currently exposes /health and /analyze.

The browser must never connect directly to MongoDB or the AI service. JWT protects private endpoints. Every business-specific query must verify that the business belongs to the authenticated user. Before production, add monitoring, stronger validation, upload controls, rate limits, deletion controls, and a privacy review.