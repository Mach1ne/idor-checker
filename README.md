# IDOR Checker

Simple Python CLI tool for testing potential IDOR (Insecure Direct Object Reference) vulnerabilities.

## Features
- Enumerate ID parameters in URLs
- Check HTTP response status codes
- Detect accessible endpoints (`200 OK`)
- Handle connection errors
- Flexible ID range (`--start`, `--end`)

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py -u https://site.com/user?id=
```

## Options

```text
-u, --url        Base URL with parameter (required)
-s, --start      Start ID (default: 1)
-e, --end        End ID (default: 10)
```

## Examples

```bash
python main.py -u https://site.com/user?id= -s 1 -e 10
python main.py -u https://site.com/user?id= -e 50
```

## Example Output

```text
https://site.com/user?id=1 → 200 [OK]
https://site.com/user?id=2 → 403 [WARN]
https://site.com/user?id=3 → ERROR

Checked IDs: 3
```

## Notes

This tool only checks HTTP responses and does not analyze response content.

A 200 OK response does not necessarily indicate a vulnerability.

For real IDOR detection, response data should be analyzed.