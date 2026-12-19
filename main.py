import sys
from os import environ, listdir, makedirs

ALPHABET = b"abcdefghijklmnopqrstuvwxyz"
SINGLE = [bytes((c,)) for c in range(256)]


def solve_case(words, start, target, length):
    if start == target:
        return 0
    word_set = set(words)
    dist_f = {start: 0}
    dist_b = {target: 0}
    front_f = [start]
    front_b = [target]
    df = db = 0
    best = None
    expanded = 0
    buckets = None
    alphabet = ALPHABET
    single = SINGLE
    while front_f and front_b:
        if best is not None and df + db + 1 >= best:
            return best
        if buckets is None and expanded > 2500:
            buckets = {}
            for w in words:
                for i in range(length):
                    key = w[:i] + b"*" + w[i + 1:]
                    if key in buckets:
                        buckets[key].append(w)
                    else:
                        buckets[key] = [w]
        if len(front_f) <= len(front_b):
            df += 1
            nxt = []
            if buckets is None:
                for w in front_f:
                    expanded += 1
                    for i in range(length):
                        pre = w[:i]
                        post = w[i + 1:]
                        orig = w[i]
                        for c in alphabet:
                            if c == orig:
                                continue
                            nb = pre + single[c] + post
                            if nb in dist_f or nb not in word_set:
                                continue
                            if nb in dist_b:
                                cand = df + dist_b[nb]
                                if best is None or cand < best:
                                    best = cand
                            dist_f[nb] = df
                            nxt.append(nb)
            else:
                for w in front_f:
                    for i in range(length):
                        bucket = buckets.pop(w[:i] + b"*" + w[i + 1:], None)
                        if not bucket:
                            continue
                        for nb in bucket:
                            if nb in dist_f:
                                continue
                            if nb in dist_b:
                                cand = df + dist_b[nb]
                                if best is None or cand < best:
                                    best = cand
                            dist_f[nb] = df
                            nxt.append(nb)
            front_f = nxt
        else:
            db += 1
            nxt = []
            if buckets is None:
                for w in front_b:
                    expanded += 1
                    for i in range(length):
                        pre = w[:i]
                        post = w[i + 1:]
                        orig = w[i]
                        for c in alphabet:
                            if c == orig:
                                continue
                            nb = pre + single[c] + post
                            if nb in dist_b or nb not in word_set:
                                continue
                            if nb in dist_f:
                                cand = db + dist_f[nb]
                                if best is None or cand < best:
                                    best = cand
                            dist_b[nb] = db
                            nxt.append(nb)
            else:
                for w in front_b:
                    for i in range(length):
                        bucket = buckets.pop(w[:i] + b"*" + w[i + 1:], None)
                        if not bucket:
                            continue
                        for nb in bucket:
                            if nb in dist_b:
                                continue
                            if nb in dist_f:
                                cand = db + dist_f[nb]
                                if best is None or cand < best:
                                    best = cand
                            dist_b[nb] = db
                            nxt.append(nb)
            front_b = nxt
    return best if best is not None else -1


def main():
    try:
        input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
        names = [n for n in listdir(input_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        with open(input_dir + "/" + names[0], "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    toks = data.split()
    if not toks:
        return
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        length = int(toks[pos])
        n = int(toks[pos + 1])
        start = toks[pos + 2]
        target = toks[pos + 3]
        words = toks[pos + 4:pos + 4 + n]
        pos += 4 + n
        out.append(str(solve_case(words, start, target, length)))
    text = "\n".join(out) + "\n"
    if names:
        out_name = names[0][:-3] + ".out" if names[0].endswith(".in") else names[0] + ".out"
        output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        makedirs(output_dir, exist_ok=True)
        with open(output_dir + "/" + out_name, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
