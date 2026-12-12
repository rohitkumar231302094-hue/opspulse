
import httpx
import time

url = "https://www.google.com"

try:
    start_time = time.perf_counter()

    response = httpx.get(url, timeout=5)

    end_time = time.perf_counter()

    response_time = (end_time - start_time) * 1000

    print("Website:", url)
    print("Status Code:", response.status_code)
    print("Response Time:", round(response_time, 2), "ms")

    if response.is_success:
        print("Website Status: UP")
    else:
        print("Website Status: HTTP ERROR")

except httpx.RequestError:
    print("Website Status: DOWN")
    print("Reason: Unable to connect to website")
