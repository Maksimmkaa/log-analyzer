def readfile(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        record = []
        content = f.read()
        record = content.split('\n')
    return record


def count_items(record):
    ip = []
    code = []
    counts_ip = {}
    counts_code = {}
    errors_401 = {}
    errors_404 = {}
    for i in record:
        sp = i.split(' ')
        if len(sp) < 3:
            continue
        if not sp[2].isdigit():
            continue
        if sp[2] == '401':
            key_error_401 = sp[0]
            if key_error_401 in errors_401:
                errors_401[key_error_401] += 1
            else:
                errors_401[key_error_401] = 1
        if sp[2] == '404':
            key_error_404 = sp[0]
            if key_error_404 in errors_404:
                errors_404[key_error_404] += 1
            else:
                errors_404[key_error_404] = 1
        ip.append(sp[0])
        code.append(sp[2])
        key_ip = sp[0]
        if key_ip in counts_ip:
            counts_ip[key_ip] += 1
        else:
            counts_ip[key_ip] = 1

        key_code = sp[2]
        if key_code in counts_code:
            counts_code[key_code] += 1
        else:
            counts_code[key_code] = 1

    return counts_ip, counts_code, errors_401, errors_404


def top_ips(counts_ip):
    top = sorted(counts_ip.items(), key=lambda x: x[1], reverse=True)
    return top[:5]

def find_suspicious(errors_401, errors_404):
    suspicious = []
    for k, v in errors_401.items():
        if v > 5:
            suspicious.append(k)
    for k, v in errors_404.items():
        if v > 20 and v not in suspicious:
            suspicious.append(k)
    return suspicious

def main():
    r = readfile('log')
    c = count_items(r)
    t = top_ips(c[0])
    s = find_suspicious(c[2], c[3])
    return (f'All: {c},\ntop 5: {t},\nsuspicious: {s}')

run = main()
print(run)