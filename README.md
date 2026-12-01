# InsightPulse
## AI-Powered Customer Feedback and Sentiment Analysis System
**Turning customer opinions into business growth.**

InsightPulse is an academic entrepreneurship project exploring how small and medium-sized businesses can collect customer feedback, understand sentiment, identify recurring service issues, and make evidence-led improvements.

### Technology
- Frontend: React, Vite, React Router, Axios, Recharts, Lucide React, SCSS
- Backend: Node.js, Express, MongoDB/Mongoose, JWT, bcrypt
- AI service: Python, FastAPI

### Project structure
- `Frontend/` — React web application
- `Backend/` — Express REST API and MongoDB models
- `AI-Service/` — sentiment analysis microservice
- `docs/` — project, architecture, business model and research notes
- `sample-data/` — synthetic test feedback

### Run locally
Prerequisites: Node.js 20+, Python 3.10+, and MongoDB local or Atlas.

1. AI service: `cd AI-Service`; create and activate a virtual environment; `pip install -r requirements.txt`; `uvicorn app.main:app --reload --port 8000`.
2. API: `cd Backend`; copy `.env.example` to `.env`; configure MongoDB URI and a long random JWT secret; run `npm install` then `npm run dev`.
3. Frontend: `cd Frontend`; run `npm install`; copy `.env.example` to `.env`; run `npm run dev`; open the Vite URL.

The dashboard currently contains clearly labelled synthetic demo figures. The AI endpoint currently uses a simple English keyword baseline for development, not a validated production model. Do not claim accuracy or multilingual support until evaluated on a labelled dataset.

Never commit secrets or real customer data. Add upload validation, rate limits, deletion controls, monitoring, and a privacy/legal review before public deployment. Proposed prices and market segments in the docs are hypotheses to validate, not market facts.
