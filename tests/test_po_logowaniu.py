from playwright.sync_api import expect

def test_login_with_valid_credentials(page):
    page.goto("http://localhost/playwright-learning/login.php")

    page.locator('input[name="user_login"]').fill("student")
    page.locator('input[name="user_password"]').fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page).to_have_url("http://localhost/playwright-learning/panel.php")