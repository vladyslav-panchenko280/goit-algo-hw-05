import timeit
from search_algorithms import boyer_moore_search, kmp_search, rabin_karp_search
from text_scrapper import TextScrapper
from text_reader import TextReader


def main():
    scrapper = TextScrapper()
    scrapper.ensure_text_files()
    reader = TextReader()
    texts = reader.read_texts() or ["", ""]
    text = texts[0]
    existing_pattern = reader.find_common_pattern() or "World"

    missing_pattern = "__pattern_not_present__"

    print(f"Pattern (existing): {existing_pattern}")
    print(f"Pattern (missing): {missing_pattern}")
    
    print(boyer_moore_search(text, existing_pattern))
    print(kmp_search(text, existing_pattern))
    print(rabin_karp_search(text, existing_pattern))

    number = 1
    setup_globals = {
        "text": text,
        "existing_pattern": existing_pattern,
        "missing_pattern": missing_pattern,
        "boyer_moore_search": boyer_moore_search,
        "kmp_search": kmp_search,
        "rabin_karp_search": rabin_karp_search,
    }

    def measure(stmt: str) -> float:
        return timeit.timeit(stmt=stmt, number=number, globals=setup_globals)

    print("\nTiming (seconds for", number, "runs):")
    print("Existing pattern:")
    print("Boyer-Moore:", f"{measure('boyer_moore_search(text, existing_pattern)'):.6f}")
    print("KMP:        ", f"{measure('kmp_search(text, existing_pattern)'):.6f}")
    print("Rabin-Karp: ", f"{measure('rabin_karp_search(text, existing_pattern)'):.6f}")

    print("Missing pattern:")
    print("Boyer-Moore:", f"{measure('boyer_moore_search(text, missing_pattern)'):.6f}")
    print("KMP:        ", f"{measure('kmp_search(text, missing_pattern)'):.6f}")
    print("Rabin-Karp: ", f"{measure('rabin_karp_search(text, missing_pattern)'):.6f}")


if __name__ == "__main__":
    main()