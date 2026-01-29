# DaySense AI - Backend3

Backend3 is a modular backend service for DaySense AI that calculates user energy states and generates personalized productivity suggestions based on behavioral metrics.

## Features
- **Energy Reasoning**: Automated 0-100 energy score calculation.
- **State Classification**: Categorizes energy into Recharge, Flow, or Focus.
- **Trend Analysis**: Detects rising or falling energy trends.
- **Personalized Suggestions**: Generates actionable productivity tips.
- **Privacy First**: Only processes aggregated metrics; no raw data storage.
- **Modular Architecture**: Built with FastAPI for high performance and scalability.

## Tech Stack
- FastAPI
- Pydantic Settings
- HTTPX (Async client)
- Firebase Admin SDK (Authentication)
- Pytest (Verification)

## Getting Started

### Prerequisites
- Python 3.9+
- Backend2 service URL

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend3
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

### Running Locally
```bash
uvicorn main:app --reload
```

## API Endpoints
- `GET /health`: Health check.
- `GET /energy/insights`: Returns energy state and suggestions. Requires Firebase JWT.

## Deployment
Can be deployed to Vercel or Render. Ensure all environment variables in `.env.example` are set in your deployment environment.
