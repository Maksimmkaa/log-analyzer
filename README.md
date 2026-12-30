# LOG ANALYZER

Log Analyzer is a program that reads a text file containing server log entries: IP address, URL path and response status code (e.g. 200, 500, 404).

## Features

- Counts requests per IP address and occurrences of each status code.
- Skips malformed lines.
- Shows the top 5 IP addresses by number of requests.
- Counts 401 and 404 errors and finds suspicious IP addresses (more than 5 errors with code 401 or more than 20 errors with code 404).

## Usage

```
python report.py
```

## Input

- The input file must be named `log`.
- The file must be in the same folder as the script.

```
10.0.0.7 /login 401
192.168.1.5 /login 401
192.168.1.10 /index.html 200
some broken line
172.16.0.3 /api 500
10.0.0.7 /admin 404
```

## Output

The result is saved to a new text file named `report`. Example for a larger log:

```
All: ({'10.0.0.7': 7, '192.168.1.5': 5, '192.168.1.10': 4, '172.16.0.3': 3, '10.0.0.15': 1, '192.168.1.22': 2}, {'401': 11, '200': 7, '404': 3, '500': 1}, {'10.0.0.7': 6, '192.168.1.5': 5}, {'10.0.0.15': 1, '172.16.0.3': 1, '10.0.0.7': 1}),
top 5: [('10.0.0.7', 7), ('192.168.1.5', 5), ('192.168.1.10', 4), ('172.16.0.3', 3), ('192.168.1.22', 2)],
suspicious: ['10.0.0.7']
```