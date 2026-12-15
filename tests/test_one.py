import playwright
from playwright.sync_api import Playwright


def test_one(playwright:Playwright):
    request = playwright.request.new_context()
    test_request=request.post("https://api.eventhub.rahulshettyacademy.com/api/auth/login",data=
        {
            "email": "admin@gmail.com",
            "password": "Admin@12345"
    })
    response = test_request.json()
    test_request.dispose()
    print(response)
    print("Token Value",response["token"])