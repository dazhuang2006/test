from app import render_page


def test_count_shows_total_quantity():
    # 2 + 3 + 1 = 6
    assert "共 6 件" in render_page()


def test_page_lists_items():
    html = render_page()
    assert "苹果" in html
    assert "橙子" in html
