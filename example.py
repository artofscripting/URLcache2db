from urlcache import URLCache
import time

def main():
    # Initialize cache with a 5-second expiration for testing
    cache = URLCache(db_path="my_cache.db", expiration_seconds=5)
    test_url = "https://httpbin.org/get"

    print("--- First Request ---")
    content1 = cache.get(test_url)
    print("Content length:", len(content1))

    print("\n--- Second Request (Immediate) ---")
    content2 = cache.get(test_url)
    print("Content length:", len(content2))

    print("\n--- Waiting for cache to expire (6 seconds) ---")
    time.sleep(6)

    print("\n--- Third Request (After expiration) ---")
    content3 = cache.get(test_url)
    print("Content length:", len(content3))
    
    # Optionally, clear expired entries
    cache.clear_expired()

if __name__ == "__main__":
    main()
