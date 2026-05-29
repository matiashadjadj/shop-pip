import requests
import os

ACCESS_TOKEN = os.environ["SHOPIFY_ACCESS_TOKEN"]
STORE = os.environ["SHOPIFY_STORE"]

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
        customer {
          firstName
          lastName
          email
        }
      }
    }
  }
}
"""

response = requests.post(
    url,
    headers={
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": ACCESS_TOKEN,
    },
    json={"query": query},
)

print(response.status_code)
print(response.json())