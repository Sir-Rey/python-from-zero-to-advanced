# Lesson 5: Web scraping

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/05-web-scraping.ipynb)

## Learning objectives

- Decide whether scraping is appropriate.
- Extract text, links and tables from HTML.
- Write a polite scraper.

## Introduction

Sometimes the data you need is on a web page, with no download button and no API. **Scraping** means reading it out of the page with a program. It's a last resort.

## First ask: may I?

1. Is there an **API or a download**? Use that.
2. Do the **terms of use** allow it?
3. What does **robots.txt** say? This file tells programs which pages to leave alone.
4. Does it contain **personal data**? Privacy laws apply, even if a page is public.
5. Could you simply **ask** the owner? Researchers often get a friendly yes.

## The idea in plain English

A web page is written in **HTML**: text inside labelled boxes, called **tags**. Scraping means saying "give me the text in every box labelled *price*".

## A practice page

```python
PAGE = """
<html><body>
  <h1>Market prices</h1>
  <p class="date">14 June 2026</p>
  <ul>
    <li class="crop" data-code="SOR">Sorghum <b>4.00</b></li>
    <li class="crop" data-code="MAI">Maize <b>3.50</b></li>
  </ul>
  <table>
    <tr><th>Market</th><th>Bags</th></tr>
    <tr><td>Tamale</td><td>120</td></tr>
    <tr><td>Techiman</td><td>300</td></tr>
  </table>
  <a href="/prices/may.html">May</a> <a href="/about.html">About us</a>
</body></html>
"""
print(len(PAGE) > 100)
```

Output:

```text
True
```

`<b>4.00</b>` is a tag with content. `class` and `data-code` are **attributes**.

## Beautiful Soup

Install it with `python -m pip install beautifulsoup4`. Colab has it.

```python continue
from bs4 import BeautifulSoup

soup = BeautifulSoup(PAGE, "html.parser")
print(soup.h1.text)
print(soup.find("p", class_="date").text)
```

Output:

```text
Market prices
14 June 2026
```

`class_` has an underscore because `class` is a Python word.

### Every item

```python continue
for item in soup.select("li.crop"):
    print(item["data-code"], item.contents[0].strip(), float(item.b.text))
```

Output:

```text
SOR Sorghum 4.0
MAI Maize 3.5
```

`select` uses **CSS selectors**: `li.crop` means "`li` tags with the class `crop`". Square brackets read an attribute.

### A table

```python continue
rows = [[cell.text for cell in row.select("th, td")] for row in soup.select("table tr")]
print(rows)
```

Output:

```text
[['Market', 'Bags'], ['Tamale', '120'], ['Techiman', '300']]
```

```python continue
import pandas as pd

table = pd.DataFrame(rows[1:], columns=rows[0]).astype({"Bags": int})
print(table["Bags"].sum())
```

Output:

```text
420
```

For simple tables, `pd.read_html(url)` does it all in one line. (It needs the `lxml` package.)

### Links

```python continue
from urllib.parse import urljoin

links = [urljoin("https://example.com/prices/", link["href"]) for link in soup.select("a[href]")]
print(links)
print([link for link in links if "/prices/" in link])
```

Output:

```text
['https://example.com/prices/may.html', 'https://example.com/about.html']
['https://example.com/prices/may.html']
```

Many links are relative. `urljoin` makes them complete.

### When something isn't there

```python continue
author = soup.find("span", class_="author")
print(author)
print(author.text if author else "no author given")
```

Output:

```text
None
no author given
```

`find` returns `None`, and `None.text` would crash.

## Find the right selector

In your browser, right-click the item and choose **Inspect**. You'll see its tag and class. Choose names that describe the content (`.price`), not the position (`div > div:nth-child(3)`), because layouts change.

## Check robots.txt

```python
from urllib.robotparser import RobotFileParser

rules = RobotFileParser()
rules.parse(["User-agent: *", "Disallow: /private/", "Crawl-delay: 5"])
print(rules.can_fetch("my-study", "https://example.com/prices/"))
print(rules.can_fetch("my-study", "https://example.com/private/list"))
print(rules.crawl_delay("my-study"))
```

Output:

```text
True
False
5
```

For a real site, use `rules.set_url("https://.../robots.txt")` and `rules.read()`.

## A polite scraper

```python
import time


def scrape(urls, fetch, allowed, delay=5, sleep=time.sleep):
    """Yield (url, page) for allowed pages, with a pause between them."""
    first = True
    for url in urls:
        if not allowed(url):
            print("skipped", url)
            continue
        if not first:
            sleep(delay)
        first = False
        yield url, fetch(url)


pages = scrape(
    ["/a", "/private/b", "/c"],
    fetch=lambda url: f"page {url}",
    allowed=lambda url: not url.startswith("/private"),
    sleep=lambda seconds: print("waiting", seconds),
)
print(list(pages))
```

Output:

```text
skipped /private/b
waiting 5
[('/a', 'page /a'), ('/c', 'page /c')]
```

Because `fetch` and `sleep` are passed in, we can test it without the internet and without waiting.

### Test with saved pages

```python
from bs4 import BeautifulSoup


def parse_price(html):
    """Return the price, or raise an error if the page has changed."""
    tag = BeautifulSoup(html, "html.parser").select_one(".price")
    if tag is None:
        raise ValueError("no price found: has the page changed?")
    return float(tag.text.replace("GHS", "").strip())


assert parse_price('<span class="price">GHS 4.50</span>') == 4.5
try:
    parse_price("<p>New design!</p>")
except ValueError as error:
    print(error)
```

Output:

```text
no price found: has the page changed?
```

Websites change without warning. Fail loudly rather than save rubbish.

## Pages built with JavaScript

If the text you see isn't in `response.text`, the page loads its data later. Open the browser's developer tools, choose **Network**, and look for a JSON request. There may be a public API behind it. Check the terms before you use it.

> **Coming from R?** The `rvest` package is very similar: `html_elements()` is `select`.

## Common mistakes

- Scraping when an API exists.
- No pause between requests.
- Trying to get around logins, CAPTCHAs or blocks. Don't: it's often illegal.
- Republishing other people's content.

## Practical applications

Collecting public market prices or weather bulletins, with permission.

## Exercises

**Level 1**

1. Name two things to check before you scrape.
2. What does the selector `li.crop` mean?

**Level 2**

3. From the practice page, make a dictionary of crop codes and prices.
4. Print the market with the most bags.

## Challenge

5. The site [books.toscrape.com](https://books.toscrape.com/) is made for practice. Collect the titles and prices from its first three pages, with a pause between them, and save them to a CSV.

## Summary

Look for an API first, check the rules and be polite. Select by meaningful names, and fail clearly when a page changes.

## Further reading

- [Beautiful Soup documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)

[← Previous](04-python-and-databases.md) | [Stage overview](../README.md) | [Next: Automating files and folders →](06-automating-files.md)
