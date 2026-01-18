from concurrent.futures import ThreadPoolExecutor


def run_parallel_tests(client, tests):
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(lambda t: t.run(), tests)
