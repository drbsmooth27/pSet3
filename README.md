# Leo's Movie Review Sentiment Analyzer API

## How to run locally

### Prerequisites
- Docker Desktop installed and running

### 1. Build the image
```
make build
```
This builds the Docker image named `leo_reviews_api_v1` from the Dockerfile.

### 2. Run the app
```
make run
```
This starts a container from the image and maps to port 8000 for FastAPI app.

### 3. Clean up
```
make clean
```
This will delete the built Docker image `leo_reviews_api_v1` from your local machine.

## Testing the API

Once the container is running, you can test it:

**Swagger docs (browser)**
Go to `http://127.0.0.1:8000/docs` to see and test all endpoints interactively.

```

### Endpoints
- `GET /health` — check that the API is running
- `GET /example` — returns a random review from the dataset
- `POST /predict` — returns predicted sentiment for a review
- `POST /predict_proba` — returns predicted sentiment with probability
