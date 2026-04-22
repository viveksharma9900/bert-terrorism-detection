# BERT Terrorism Text Detection API

ML-powered REST API jo text classify karta hai — terrorism related hai ya normal.

## Tech Stack
- Python + Flask
- HuggingFace Transformers (BERT)
- Docker + docker-compose

## Run Karo
```bash
docker-compose up --build
```

## API Use Karo
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "We will attack the city tomorrow"}'
```

## Expected Output
```json
{
  "label": "terrorism",
  "confidence": 0.94,
  "text": "We will attack the city tomorrow"
}
```
