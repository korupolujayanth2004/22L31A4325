# URL Shortener Microservice
# Setup & Run
1. Clone the repo:
git clone https://github.com/korupolujayanth2004/22L31A4325.git
cd 22L31A4325

2. Install dependencies:
pip install fastapi uvicorn httpx pydantic
3. Set environment variable BEARER_TOKEN with your logging API token:

4. Run the FastAPI app:
uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000

5. Open API docs in browser:
http://localhost:8000/docs
