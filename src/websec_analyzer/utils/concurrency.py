from concurrent.futures import ThreadPoolExecutor, as_completed

def run_in_parallel(func, args_list, max_workers=5):
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_arg = {executor.submit(func, *args): args for args in args_list}
        for future in as_completed(future_to_arg):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                results.append(e)
    return results