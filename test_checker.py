from rtl_a11y_check.checker import check_html_text


def codes(html: str) -> set[str]:
    return {finding.code for finding in check_html_text(html)}


def test_valid_persian_page_has_no_findings() -> None:
    html = """
    <!doctype html>
    <html lang="fa" dir="rtl">
      <head><title>نمونه</title></head>
      <body>
        <label for="name">نام</label>
        <input id="name">
        <img src="logo.png" alt="نشان پروژه">
        <a href="/about">درباره</a>
        <button>ذخیره</button>
      </body>
    </html>
    """
    assert check_html_text(html) == []


def test_rtl_language_requires_rtl_direction() -> None:
    html = '<html lang="fa"><head><title>x</title></head><body></body></html>'
    assert "RTL003" in codes(html)


def test_unlabelled_input_is_reported() -> None:
    html = """
    <html lang="en"><head><title>x</title></head>
    <body><input id="email"></body></html>
    """
    assert "A11Y002" in codes(html)


def test_missing_alt_is_reported() -> None:
    html = """
    <html lang="en"><head><title>x</title></head>
    <body><img src="x.png"></body></html>
    """
    assert "A11Y001" in codes(html)
