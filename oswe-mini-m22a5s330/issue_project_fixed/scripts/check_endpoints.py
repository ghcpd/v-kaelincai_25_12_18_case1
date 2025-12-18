#!/usr/bin/env python
import urllib.request, json

def get(url):
    try:
        resp = urllib.request.urlopen(url)
        body = resp.read().decode()
        try:
            parsed = json.loads(body)
        except Exception:
            parsed = body
        return resp.status, parsed
    except Exception as e:
        return None, str(e)

if __name__ == '__main__':
    base = 'http://127.0.0.1:5000'
    for path in ['/api/health', '/api/register']:
        url = base + path
        if path == '/api/register':
            # test three payloads
            payloads = [
                {"username":"u","email":"e@x.com","birth_date":"1990-05-15"},
                {"username":"u","email":"e@x.com","birth_date":"05/15/1990"},
                {"username":"u","email":"e@x.com","birth_date":"15/05/1990"}
            ]
            for p in payloads:
                req = urllib.request.Request(url, data=json.dumps(p).encode(), headers={'Content-Type':'application/json'})
                try:
                    resp = urllib.request.urlopen(req)
                    print(f"POST {path} {p['birth_date']} ->", resp.status, json.loads(resp.read().decode()))
                except Exception as e:
                    print(f"POST {path} {p['birth_date']} -> ERROR: {e}")
        else:
            status, out = get(url)
            print(f"GET {path} ->", status, out)
