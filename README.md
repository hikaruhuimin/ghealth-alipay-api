# Global Health Alipay API Gateway

FastAPI-based API gateway for integrating Alipay AI Collect service with Global Health website (ghealthorg.com).

## Features

- Receives calls from Alipay AI Collect API
- Validates Alipay signatures
- Forwards requests to ghealthorg.com existing APIs
- Returns results to Alipay

## API Mappings

| Alipay Endpoint | ghealthorg.com API | Description |
|----------------|-------------------|-------------|
| `/api/health-report` | `/api/v1/lab-reports/interpret-text` | Lab report interpretation |
| `/api/diet-plan` | `/api/v1/chat` | Diet plan generation |
| `/api/japan-medical` | `/api/v1/regenerative/treatments` | Japan medical tourism |
| `/api/subhealth-test` | `/api/v1/health/reports` | Sub-health assessment |
| `/api/medical-beauty` | `/api/v1/content` | Medical beauty info |
| `/api/sleep-assessment` | `/api/v1/chat` | Sleep quality assessment |
| `/api/women-health` | `/api/v1/chat` | Women's health consultation |
| `/api/tcm-constitution` | `/api/v1/chat` | TCM constitution analysis |
| `/api/vaccine-consult` | `/api/v1/chat` | Vaccine consultation |
| `/api/anti-aging` | `/api/v1/regenerative/assess` | Anti-aging assessment |

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Place your Alipay private key:
```bash
cp your_app_private_key.pem ./支付宝AI收/app_private_key.pem
```

3. Configure environment variables:
```bash
export ALIPAY_APP_ID="2021006151672743"
export ALIPAY_PRIVATE_KEY_PATH="./支付宝AI收/app_private_key.pem"
export ALIPAY_PUBLIC_KEY_PATH="./支付宝AI收/alipay_public_key.pem"
export GHEALTH_API_BASE="https://ghealthorg.com"
```

4. Run the server:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Deploy to Zeabur

1. Push to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Alipay API Gateway"
git branch -M main
git remote add origin https://github.com/hikaruhuimin/ghealth-alipay-api.git
git push -u origin main
```

2. Connect to Zeabur:
   - Go to https://zeabur.com
   - Connect your GitHub account
   - Create new project
   - Select `hikaruhuimin/ghealth-alipay-api`
   - Deploy

3. Configure environment variables in Zeabur dashboard.

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `ALIPAY_APP_ID` | Alipay App ID | Yes |
| `ALIPAY_PRIVATE_KEY_PATH` | Path to app private key | Yes |
| `ALIPAY_PUBLIC_KEY_PATH` | Path to Alipay public key | Yes |
| `GHEALTH_API_BASE` | ghealthorg.com base URL | Yes |
| `ADMIN_KEY` | Admin panel access key | Yes |

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## License

MIT
