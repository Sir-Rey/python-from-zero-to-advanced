# Lesson 1: How the web works

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/01-how-the-web-works.ipynb)

## Learning objectives

- Explain clients, servers and HTTP.
- Send GET and POST requests.
- Read status codes and JSON answers.

## Introduction

When you open a website, your browser sends a message and gets an answer. Your Python programs can do the same.

## The idea in plain English

Think of a library with a counter. You (the **client**) fill in a request slip. The librarian (the **server**) brings the book, or says it isn't there. **HTTP** is the form that every slip follows.

| Method | Meaning | Like |
|---|---|---|
| GET | Give me something | Borrowing a book |
| POST | Here is something new | Donating a book |
| PUT or PATCH | Change something | Correcting the catalogue |
| DELETE | Remove something | Withdrawing a book |

An **API** is a counter made for programs. It answers with data, usually JSON, and not with a web page.

## Why it matters

Weather services, gene databases and satellite archives all work this way.

## Anatomy of an address

```python
from urllib.parse import parse_qs, urlsplit

parts = urlsplit("https://api.example.com/v1/rain?site=Tamale&days=7")
print(parts.scheme, parts.netloc, parts.path)
print(parse_qs(parts.query))
```

Output:

```text
https api.example.com /v1/rain
{'site': ['Tamale'], 'days': ['7']}
```

The scheme, the server, the path, and the options after the `?`.

## A practice server

So that you can experiment safely, this cell starts a tiny API **on your own computer**. You don't need to understand the code yet.

```python
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

PLOTS = {"1": {"plot": 1, "variety": "A"}, "2": {"plot": 2, "variety": "B"}}


class PracticeAPI(BaseHTTPRequestHandler):
    def reply(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        name = self.path.strip("/").split("/")[-1]
        if self.path == "/plots":
            self.reply(200, list(PLOTS.values()))
        elif name in PLOTS:
            self.reply(200, PLOTS[name])
        else:
            self.reply(404, {"error": "not found"})

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if "variety" not in data:
            self.reply(400, {"error": "variety is required"})
            return
        number = len(PLOTS) + 1
        PLOTS[str(number)] = {"plot": number, **data}
        self.reply(201, PLOTS[str(number)])

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), PracticeAPI)
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_port}"
print("ready")
```

Output:

```text
ready
```

`127.0.0.1` always means "this computer". It is also called `localhost`.

## GET

```python continue
import requests

response = requests.get(f"{URL}/plots", timeout=5)
print(response.status_code, response.headers["Content-Type"])
print(response.json())
```

Output:

```text
200 application/json
[{'plot': 1, 'variety': 'A'}, {'plot': 2, 'variety': 'B'}]
```

### One item

```python continue
print(requests.get(f"{URL}/plots/2", timeout=5).json()["variety"])
```

Output:

```text
B
```

### Something that doesn't exist

```python continue
response = requests.get(f"{URL}/plots/99", timeout=5)
print(response.status_code, response.ok, response.json())
```

Output:

```text
404 False {'error': 'not found'}
```

`requests` doesn't raise an error by itself. Check `.ok`, or call `.raise_for_status()`.

## POST

```python continue
response = requests.post(f"{URL}/plots", json={"variety": "C"}, timeout=5)
print(response.status_code, response.json())
print(len(requests.get(f"{URL}/plots", timeout=5).json()), "plots now")
```

Output:

```text
201 {'plot': 3, 'variety': 'C'}
3 plots now
```

`json=` sends your dictionary in the **body** of the request. 201 means "created".

### A mistake in the data

```python continue
response = requests.post(f"{URL}/plots", json={"height": 150}, timeout=5)
print(response.status_code, response.json()["error"])
```

Output:

```text
400 variety is required
```

## More examples

### Headers

```python
import requests

request = requests.Request(
    "GET", "https://example.com", headers={"User-Agent": "sorghum-study (you@example.com)"}
).prepare()
print(request.headers["User-Agent"])
```

Output:

```text
sorghum-study (you@example.com)
```

**Headers** carry extra information. A clear `User-Agent` tells the owner who you are.

### What gets sent

```python
import requests

request = requests.Request("POST", "https://example.com/plots", json={"variety": "C"}).prepare()
print(request.method, request.headers["Content-Type"])
print(request.body)
```

Output:

```text
POST application/json
b'{"variety": "C"}'
```

### Families of status codes

```python
def explain(status):
    """Return the meaning of a status code's family."""
    meanings = {2: "success", 3: "moved", 4: "your request has a problem", 5: "the server has a problem"}
    return meanings[status // 100]


print([explain(status) for status in [200, 301, 404, 503]])
```

Output:

```text
['success', 'moved', 'your request has a problem', 'the server has a problem']
```

With a 4xx code, fix your request. With a 5xx code, wait and try again.

> **Coming from R?** In `httr2`, this is `request(url) |> req_perform() |> resp_body_json()`.

## Common mistakes

- **Sending a POST twice.** You may create two records. GET is safe to repeat, and POST isn't.
- **Putting passwords in the address.** Addresses are stored in logs and browser histories.
- **`http` instead of `https`** on the internet. Only `https` is encrypted.

## Practical applications

Sending field observations from a phone to a lab database.

## Exercises

**Level 1**

1. Which method asks for data, and which one adds it?
2. What do codes starting with 4 have in common?

**Level 2**

3. Use the practice server to add two plots, then list all varieties.
4. Take `https://api.example.com/v2/soil?ph=6&site=N` apart with `urlsplit`.

## Challenge

5. Add DELETE to the practice server with a `do_DELETE` method, and test it with `requests.delete`.

## Summary

Clients send requests, and servers answer with a status code and data. GET reads, and POST adds.

## Further reading

- [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)

[Stage overview](../README.md) | [Next: Working with APIs →](02-working-with-apis.md)
