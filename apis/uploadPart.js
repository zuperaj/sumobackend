fetch("https://stagingv2.zuperpro.com/api/product", {
  "headers": {
    "accept": "application/json, text/plain, */*",
    "accept-language": "en-US,en;q=0.9",
    "authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHBpcmVzIjoxNzcyODExMzUyNDg4LCJjb21wYW55Ijp7ImNvbXBhbnlfdWlkIjoiNDgzMGJjZmUtOGYwNi00NjViLTg1NDQtOTk5MWYyMjJlOWE5In0sInVzZXIiOnsiY29tcGFueV9pZCI6NzIwNiwiZW1haWwiOiJ5dXZhcmFqQHp1cGVyLmNvIiwidXNlcl9pZCI6NTAyNTgsInVzZXJfdWlkIjoiOTJlMjA3OGMtNzYwOC00MTkyLTg2NjUtZDAwYmVkYzFmYTY2Iiwicm9sZSI6eyJyb2xlX3VpZCI6IjUwNGU0ZWFjLWZmN2QtMTFlNy04YmU1LTBlZDVmODlmNzE4YiIsInJvbGVfbmFtZSI6IkFkbWluIiwicm9sZV9rZXkiOiJBRE1JTiJ9LCJmaXJzdF9uYW1lIjoiWXV2YXJhaiIsImxhc3RfbmFtZSI6IlNhbmthciJ9LCJsb2dpbl90eXBlIjoiSU5URVJOQUwiLCJzZXNzaW9uIjp7InVzZXJfc2Vzc2lvbl91aWQiOiJiZjdjYjAzNS1lOGJmLTQ4NWQtYjVhMy05N2E4NTIwYmU3OWYiLCJ1c2VyX3Nlc3Npb25faWQiOjEwNDI5MH0sImlhdCI6MTc3MjcyNDk1Mn0.ETebK6AxE-GlPuY0-eZUxRsut41bQjYSqYYIlfqqn5I",
    "content-type": "application/json",
    "priority": "u=1, i",
    "sec-ch-ua": "\"Not:A-Brand\";v=\"99\", \"Google Chrome\";v=\"145\", \"Chromium\";v=\"145\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "x-zuper-client": "WEB_APP",
    "x-zuper-client-version": "3.0",
    "Referer": "https://stagingv3.zuperpro.com/"
  },
  "body": "{\"product\":{\"prefix\":\"\",\"product_name\":\"TEST\",\"product_id\":\"123\",\"is_available\":true,\"product_category\":\"0bfb588f-436a-4fa1-8431-65a7cd8d60ab\",\"price\":12,\"min_quantity\":1,\"currency\":\"\",\"quantity\":1,\"product_manual_link\":\"\",\"product_description\":\"\",\"product_image\":\"\",\"product_type\":\"PARTS\",\"pricing_level\":\"BUNDLE\",\"purchase_price\":10,\"brand\":\"\",\"track_quantity\":true,\"specification\":\"\",\"has_custom_tax\":false,\"meta_data\":[],\"uom\":\"\",\"is_billable\":true,\"consider_profitability\":true,\"is_commissionable\":true,\"location_availability\":[{\"location\":\"a48aea41-5ec3-4b7b-9edf-825d3adb7e9d\",\"min_quantity\":1,\"quantity\":1,\"serial_nos\":[]}],\"tax\":{\"tax_exempt\":false,\"tax_name\":\"\",\"tax_rate\":\"\"},\"markup\":null,\"product_files\":[],\"formula\":null,\"option\":{\"customer_selection\":false,\"option_label\":\"Option\",\"option_values\":[]}},\"vendor\":[]}",
  "method": "POST"
});


[{
    "product": {
        "prefix": "",
        "product_name": "TEST", //Name //*required
        "product_id": "123", //*required // need to generate a sequence like M0001, M0002, etc if it is part, if it is service .
        "is_available": true,
        "product_category": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab", //*required
        "price": 12, //*required
        "min_quantity": 1, //*required
        "currency": "",
        "quantity": 1, //*required
        "product_manual_link": "",
        "product_description": "", //Description
        "product_image": "",
        "product_type": "PARTS", //*required //PARTS
        "pricing_level": "BUNDLE",
        "purchase_price": 10,
        "brand": "",
        "track_quantity": true,
        "specification": "",
        "has_custom_tax": false,
        "meta_data": [],
        "uom": "",
        "is_billable": true,
        "consider_profitability": true,
        "is_commissionable": true,
        "location_availability": [
            {
                "location": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                "min_quantity": 1,
                "quantity": 1,
                "serial_nos": []
            }
        ],
        "tax": {
            "tax_exempt": false,
            "tax_name": "",
            "tax_rate": ""
        },
        "markup": null,
        "product_files": [],
        "formula": null,
        "option": {
            "customer_selection": false,
            "option_label": "Option",
            "option_values": []
        }
    },
    "vendor": []
}]