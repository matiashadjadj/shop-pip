import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file(
    "credentials.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

sheet = client.open("Shopify Sales Data").worksheet("orders")

sheet.update(
    "A1",
    [["Order ID", "Customer", "Total"],
     ["1001", "Matias", "549.95"]]
)

print("Success!")