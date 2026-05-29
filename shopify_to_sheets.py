import requests
import gspread
from google.oauth2.service_account import Credentials
import os

# -------------------
# Shopify credentials
# -------------------

ACCESS_TOKEN = os.environ["SHOPIFY_ACCESS_TOKEN"]
STORE = os.environ["SHOPIFY_STORE"]

# -------------------
# Google Sheets setup
# -------------------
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

# -------------------
# Shopify GraphQL query
# -------------------
query = """
{
  orders(first: 10) {
    edges {
      node {
        id
        name
        createdAt
        displayFinancialStatus
        displayFulfillmentStatus
        totalPriceSet {
          shopMoney {
            amount
            currencyCode
          }
        }
      }
    }
  }
}
"""

response = requests.post(
    SHOPIFY_URL,
    headers={
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": ACCESS_TOKEN,
    },
    json={"query": query},
)

data = response.json()

if response.status_code != 200 or "errors" in data:
    print("Shopify API error:")
    print(data)
    exit()

# -------------------
# Convert Shopify data to Google Sheets rows
# -------------------
rows = [[
    "Order ID",
    "Order Name",
    "Created At",
    "Financial Status",
    "Fulfillment Status",
    "Total Price",
    "Currency",
]]

orders = data["data"]["orders"]["edges"]

for edge in orders:
    order = edge["node"]
    money = order["totalPriceSet"]["shopMoney"]
    customer = order.get("customer") or {}

    rows.append([
        order["id"],
        order["name"],
        order["createdAt"],
        order["displayFinancialStatus"],
        order["displayFulfillmentStatus"],
        money["amount"],
        money["currencyCode"],
        customer.get("firstName", ""),
        customer.get("lastName", ""),
        customer.get("email", "")
    ])

# -------------------
# Write to Google Sheet
# -------------------
sheet.clear()
sheet.update("A1", rows)

print(f"Success! Wrote {len(orders)} Shopify orders to Google Sheets.")