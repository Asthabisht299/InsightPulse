# Testing Plan
- Auth: registration, duplicate email, weak password, login, invalid credentials, missing/expired token.
- Ownership: one user cannot access another user's business or feedback.
- Feedback: ratings 1–5, missing comments, long text, valid feedback, unavailable AI service.
- Dashboard: empty data, mixed sentiment counts, rating averages.
- AI baseline: positive, negative, neutral, mixed cues, whitespace, long input; document limitations.
- Frontend: mobile layout, navigation, search, empty states, production build.
- Release: dependency audit, rate limiting, upload validation, privacy review, labelled model evaluation.