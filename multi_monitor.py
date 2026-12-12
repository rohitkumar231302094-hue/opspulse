
import httpx
import time

websites = [
    "https://example.com",
    "https://www.google.com",
    "https://www.github.com"
]

def check_website(url):

    try:
        start_time = time.perf_counter()

        response = httpx.get(
    url,
    timeout=5,
    follow_redirects=True
)

        end_time = time.perf_counter()

        response_time = (end_time - start_time) * 1000

        if response.is_success:
          status = "UP"
        elif response.is_redirect:
          status = "REDIRECT"
        else:
          status = "HTTP ERROR"

        print("\nWebsite:", url)
        print("Status Code:", response.status_code)
        print("Response Time:", round(response_time, 2), "ms")
        print("Website Status:", status)

    except httpx.RequestError:
        print("\nWebsite:", url)
        print("Website Status: DOWN")
        print("Reason: Connection failed")


def main():
    print("===== OpsPulse Monitoring System =====")

    for website in websites:
        check_website(website)


main()
