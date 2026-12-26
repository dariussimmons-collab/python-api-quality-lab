# Breakfast timings

Local slow-service on port 5001, one second per lookup. HTTPX uses a 1.5 second limit per call. The Flask route has a two second batch deadline.

Sequential calls, no batch deadline

3.178, 3.038, 3.036 seconds (min 3.036, mean 3.084)

Concurrent Flask test client requests

1.036, 1.023, 1.023 seconds (min 1.023, mean 1.027)

HTTP 200 

    {"items": [{"calories": 42, "ingredient": "milk", "status": "ok"}, {"calories": 59, "ingredient": "yogurt", "status": "ok"}, {"calories": 304, "ingredient": "honey", "status": "ok"}], "per": "100 g", "status": "ok"}

Unavailable service simulated with a closed local port

0.013, 0.010, 0.008 seconds (min 0.008, mean 0.010)

HTTP 200 

    {"items": [{"calories": null, "ingredient": "milk", "status": "fallback"}, {"calories": null, "ingredient": "yogurt", "status": "fallback"}, {"calories": null, "ingredient": "honey", "status": "fallback"}], "per": "100 g", "status": "fallback"}

Async lets all three independent requests wait together. Sequential calls stack those waits. Threads can overlap them too, but an async client already fits this view without a separate thread pool.

Service stopped on port 5001. HTTP 200 in 0.17 seconds.

    {"items":[{"calories":null,"ingredient":"milk","status":"fallback"},{"calories":null,"ingredient":"yogurt","status":"fallback"},{"calories":null,"ingredient":"honey","status":"fallback"}],"per":"100 g","status":"fallback"}

