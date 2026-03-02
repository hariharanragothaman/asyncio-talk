from src.scraping.async_scrape import extract_title


def test_extract_title_from_title_tag():
    html = "<html><head><title>  Hello World  </title></head><body></body></html>"
    assert extract_title(html) == "Hello World"


def test_extract_title_from_h1():
    html = "<html><head></head><body><h1>Main Heading</h1></body></html>"
    assert extract_title(html) == "Main Heading"


def test_extract_title_no_title():
    html = "<html><head></head><body><p>No heading here</p></body></html>"
    assert extract_title(html) == "(no title)"


def test_extract_title_empty_title_tag():
    html = "<html><head><title></title></head><body><h1>Fallback</h1></body></html>"
    assert extract_title(html) == "Fallback"
