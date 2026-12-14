def total_of(*amounts):
    print(type(amounts), amounts)
    return sum(amounts)

print(total_of(100, 250, 75))


def build_conn_str(**cfg):
    return ";".join(f"{k}={v}" for k, v in cfg.items())

print(build_conn_str(host="localhost", port=5432, db="shopkart"))


def stats(values):
    return min(values), max(values), sum(values) / len(values)

lo, hi, avg = stats([540, 1799, 2098])
print(lo, hi, round(avg, 1))