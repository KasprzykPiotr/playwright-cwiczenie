from playwright.sync_api import expect


def test_home_page_has_main_heading(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Rozpocznij testowanie").click()

    #expect(page).to_have_url()
    assert "login.php" in page.url