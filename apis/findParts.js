fetch("https://stagingv2.zuperpro.com/api/product/filter", {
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
  "body": "{\"limit\":15,\"page\":1,\"filter_rules\":[],\"preferred_timezone\":\"America/New_York\",\"filter_rule_operator\":\"AND\"}",
  "method": "POST"
});


[{
    "type": "success",
    "data": [
        {
            "product_uid": "ad36e43c-5d61-4a8c-a101-b5ee5daeec70",
            "prefix": "",
            "product_id": "5678",
            "product_category": {
                "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                "category_name": "test"
            },
            "product_image": "",
            "product_barcode": "",
            "product_files": [],
            "brand": "",
            "specification": "",
            "uom": "",
            "product_name": "fdz",
            "product_description": "",
            "plain_text_description": "",
            "markdown_description": "",
            "product_type": "PARTS",
            "associated_products": [],
            "product_manual_link": "",
            "location_availability": [
                {
                    "location": {
                        "location_uid": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                        "location_name": "warehouse",
                        "is_deleted": false
                    },
                    "quantity": 1,
                    "min_quantity": 1,
                    "serial_nos": [],
                    "_id": "69a5b0e1f5dcb49dd00eb690",
                    "created_at": "2026-03-02T15:46:41.176Z"
                }
            ],
            "track_quantity": true,
            "quantity": 1,
            "min_quantity": 1,
            "low_stock": false,
            "currency": "",
            "price": 45,
            "purchase_price": null,
            "has_custom_tax": false,
            "tax": {
                "tax_exempt": false
            },
            "is_available": true,
            "is_billable": true,
            "formula": null,
            "option": {
                "option_label": "Option",
                "customer_selection": false,
                "option_values": []
            },
            "is_deleted": false,
            "created_by": {
                "user_uid": "92e2078c-7608-4192-8665-d00bedc1fa66",
                "first_name": "Yuvaraj",
                "last_name": "Sankar",
                "email": "yuvaraj@zuper.co",
                "external_login_id": null,
                "home_phone_number": null,
                "designation": "Hello",
                "emp_code": "Z375",
                "prefix": null,
                "work_phone_number": "9042456776",
                "mobile_phone_number": null,
                "profile_picture": null,
                "hourly_labor_charge": null,
                "is_active": true,
                "is_deleted": false,
                "created_at": "2026-02-18T15:40:19.000Z",
                "updated_at": "2026-02-18T15:40:19.000Z",
                "last_login_at": null
            },
            "business_unit": [],
            "created_at": "2026-03-02T15:46:41.176Z",
            "product_no": 1,
            "id": "undefined",
            "custom_fields": []
        },
        {
            "product_uid": "a3e15c8c-e15d-4fa6-a498-0d53f02fd9fd",
            "product_no": 2,
            "product_id": "FGHJK",
            "product_category": {
                "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                "category_name": "test"
            },
            "product_image": "",
            "product_barcode": "",
            "product_files": [],
            "uom": "EA",
            "product_name": "**3/8 INCH PLYWOOD DISCLAIMER**",
            "product_description": "**3/8 INCH PLYWOOD DISCLAIMER**\r\nNote, it is advised by JGL Roofing & Exteriors that all of the old, very thin 3/8 plywood currently installed across the roof be replaced fully with new up-to-roofing-standards 1/2 CDX/FRT plywood decking.\r\nThis recommendation has been given to the client and client understands that the current 3/8 plywood may lead to a premature roof element or full roof failure of the new to-be-installed roofing system. \r\nJGL Roofing & Exteriors cannot be held liable in any way for any shingle slippage, shingle wind damage, nail pops, concavity between rafters, full roofing system failure, etc...caused by the lack of structural integrity of the old, thin 3/8 plywood. There is no warranty whatsoever on this roofing system from JGL Roofing & Exteriors for issues caused by failing plywood decking.\r\nIf the CertainTeed 5 Star Warranty is elected that system material and labor coverage is not waived, however, the shingle manufacturers also do not warranty any failures due to the wood decking on a structure. \r\nAny current plywood discovered to be damaged or compromised beyond use after the old roof is removed will be replaced as required on a per sheet basis described in the terms & conditions, up to 100% of the wood decking.",
            "plain_text_description": "",
            "markdown_description": "",
            "product_type": "PARTS",
            "product_manual_link": "",
            "location_availability": [
                {
                    "location": {
                        "location_uid": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                        "location_name": "warehouse",
                        "is_deleted": false
                    },
                    "quantity": 1,
                    "min_quantity": 1,
                    "serial_nos": [],
                    "created_at": "2026-03-03T19:04:29.288Z",
                    "_id": "69a730bd400d7c117c5814e8"
                }
            ],
            "track_quantity": true,
            "quantity": 1,
            "min_quantity": 1,
            "low_stock": false,
            "currency": "",
            "price": 1,
            "purchase_price": null,
            "has_custom_tax": false,
            "tax": {
                "tax_rate": null,
                "tax_name": null,
                "tax_exempt": false,
                "_id": "69a730bd400d7c117c5814e9"
            },
            "is_available": true,
            "is_billable": true,
            "is_deleted": false,
            "created_by": {
                "user_uid": "92e2078c-7608-4192-8665-d00bedc1fa66",
                "first_name": "Yuvaraj",
                "last_name": "Sankar",
                "email": "yuvaraj@zuper.co",
                "external_login_id": null,
                "home_phone_number": null,
                "designation": "Hello",
                "emp_code": "Z375",
                "prefix": null,
                "work_phone_number": "9042456776",
                "mobile_phone_number": null,
                "profile_picture": null,
                "hourly_labor_charge": null,
                "is_active": true,
                "is_deleted": false,
                "created_at": "2026-02-18T15:40:19.000Z",
                "updated_at": "2026-02-18T15:40:19.000Z",
                "last_login_at": null
            },
            "associated_products": [],
            "created_at": "2026-03-03T19:04:29.292Z",
            "id": "undefined",
            "custom_fields": []
        },
        {
            "product_uid": "115c6a53-45ad-40c2-a7e1-77ce19444332",
            "prefix": "",
            "product_id": "sdd",
            "product_category": {
                "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                "category_name": "test"
            },
            "product_image": "",
            "product_barcode": "",
            "product_files": [],
            "brand": "",
            "specification": "",
            "uom": "",
            "product_name": "ddf",
            "product_description": "",
            "plain_text_description": "",
            "markdown_description": "",
            "product_type": "BUNDLE",
            "pricing_level": "BUNDLE",
            "associated_products": [
                {
                    "product": {
                        "product_uid": "ad36e43c-5d61-4a8c-a101-b5ee5daeec70",
                        "prefix": "",
                        "product_id": "5678",
                        "product_category": {
                            "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                            "category_name": "test",
                            "business_unit": []
                        },
                        "product_image": "",
                        "brand": "",
                        "specification": "",
                        "uom": "",
                        "product_name": "fdz",
                        "product_description": "",
                        "product_type": "PARTS",
                        "location_availability": [
                            {
                                "location": {
                                    "location_uid": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                                    "location_name": "warehouse",
                                    "is_deleted": false
                                },
                                "quantity": 1,
                                "min_quantity": 1,
                                "serial_nos": [],
                                "_id": "69a5b0e1f5dcb49dd00eb690",
                                "created_at": "2026-03-02T15:46:41.176Z"
                            }
                        ],
                        "price": 45,
                        "purchase_price": null,
                        "has_custom_tax": false,
                        "tax": {
                            "tax_exempt": false
                        },
                        "is_available": true,
                        "is_billable": true,
                        "formula": null,
                        "is_deleted": false,
                        "business_unit": [],
                        "product_no": 1
                    },
                    "quantity": 1,
                    "preferred_product": false
                },
                {
                    "product": {
                        "product_uid": "a3e15c8c-e15d-4fa6-a498-0d53f02fd9fd",
                        "product_no": 2,
                        "product_id": "FGHJK",
                        "product_category": {
                            "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                            "category_name": "test",
                            "business_unit": []
                        },
                        "product_image": "",
                        "uom": "EA",
                        "product_name": "**3/8 INCH PLYWOOD DISCLAIMER**",
                        "product_description": "**3/8 INCH PLYWOOD DISCLAIMER**\r\nNote, it is advised by JGL Roofing & Exteriors that all of the old, very thin 3/8 plywood currently installed across the roof be replaced fully with new up-to-roofing-standards 1/2 CDX/FRT plywood decking.\r\nThis recommendation has been given to the client and client understands that the current 3/8 plywood may lead to a premature roof element or full roof failure of the new to-be-installed roofing system. \r\nJGL Roofing & Exteriors cannot be held liable in any way for any shingle slippage, shingle wind damage, nail pops, concavity between rafters, full roofing system failure, etc...caused by the lack of structural integrity of the old, thin 3/8 plywood. There is no warranty whatsoever on this roofing system from JGL Roofing & Exteriors for issues caused by failing plywood decking.\r\nIf the CertainTeed 5 Star Warranty is elected that system material and labor coverage is not waived, however, the shingle manufacturers also do not warranty any failures due to the wood decking on a structure. \r\nAny current plywood discovered to be damaged or compromised beyond use after the old roof is removed will be replaced as required on a per sheet basis described in the terms & conditions, up to 100% of the wood decking.",
                        "product_type": "PARTS",
                        "location_availability": [
                            {
                                "location": {
                                    "location_uid": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                                    "location_name": "warehouse",
                                    "is_deleted": false
                                },
                                "quantity": 1,
                                "min_quantity": 1,
                                "serial_nos": [],
                                "created_at": "2026-03-03T19:04:29.288Z",
                                "_id": "69a730bd400d7c117c5814e8"
                            }
                        ],
                        "price": 1,
                        "purchase_price": null,
                        "has_custom_tax": false,
                        "tax": {
                            "tax_rate": null,
                            "tax_name": null,
                            "tax_exempt": false,
                            "_id": "69a730bd400d7c117c5814e9"
                        },
                        "is_available": true,
                        "is_billable": true,
                        "is_deleted": false
                    },
                    "quantity": 1,
                    "preferred_product": false
                }
            ],
            "product_manual_link": "",
            "location_availability": [],
            "track_quantity": true,
            "quantity": 0,
            "min_quantity": 0,
            "low_stock": false,
            "currency": "",
            "price": 46,
            "purchase_price": 0,
            "has_custom_tax": false,
            "tax": {
                "tax_exempt": false
            },
            "is_available": true,
            "is_billable": true,
            "formula": null,
            "option": {
                "option_label": "Option",
                "customer_selection": false,
                "option_values": []
            },
            "is_deleted": false,
            "created_by": {
                "user_uid": "92e2078c-7608-4192-8665-d00bedc1fa66",
                "first_name": "Yuvaraj",
                "last_name": "Sankar",
                "email": "yuvaraj@zuper.co",
                "external_login_id": null,
                "home_phone_number": null,
                "designation": "Hello",
                "emp_code": "Z375",
                "prefix": null,
                "work_phone_number": "9042456776",
                "mobile_phone_number": null,
                "profile_picture": null,
                "hourly_labor_charge": null,
                "is_active": true,
                "is_deleted": false,
                "created_at": "2026-02-18T15:40:19.000Z",
                "updated_at": "2026-02-18T15:40:19.000Z",
                "last_login_at": null
            },
            "business_unit": [],
            "created_at": "2026-03-03T19:08:31.920Z",
            "product_no": 3,
            "id": "undefined",
            "custom_fields": []
        },
        {
            "product_uid": "98a4aa2a-0fd1-4c1f-be02-22bef9d78f3e",
            "prefix": "",
            "product_id": "5678g",
            "product_category": {
                "category_uid": "0bfb588f-436a-4fa1-8431-65a7cd8d60ab",
                "category_name": "test"
            },
            "product_image": "",
            "product_barcode": "",
            "product_files": [],
            "brand": "",
            "specification": "",
            "uom": "",
            "product_name": "fdzbn",
            "product_description": "",
            "plain_text_description": "",
            "markdown_description": "",
            "product_type": "PARTS",
            "associated_products": [],
            "product_manual_link": "",
            "location_availability": [
                {
                    "location": {
                        "location_uid": "a48aea41-5ec3-4b7b-9edf-825d3adb7e9d",
                        "location_name": "warehouse",
                        "is_deleted": false
                    },
                    "quantity": 3,
                    "min_quantity": 3,
                    "serial_nos": [],
                    "_id": "69a73b659808f450d21a1e5c",
                    "created_at": "2026-03-03T19:49:57.181Z"
                }
            ],
            "track_quantity": true,
            "quantity": 3,
            "min_quantity": 3,
            "low_stock": false,
            "currency": "",
            "price": 45,
            "purchase_price": null,
            "has_custom_tax": false,
            "tax": {
                "tax_exempt": false
            },
            "is_available": true,
            "is_billable": true,
            "formula": null,
            "option": {
                "option_label": "Option",
                "customer_selection": false,
                "option_values": []
            },
            "is_deleted": false,
            "created_by": {
                "user_uid": "92e2078c-7608-4192-8665-d00bedc1fa66",
                "first_name": "Yuvaraj",
                "last_name": "Sankar",
                "email": "yuvaraj@zuper.co",
                "external_login_id": null,
                "home_phone_number": null,
                "designation": "Hello",
                "emp_code": "Z375",
                "prefix": null,
                "work_phone_number": "9042456776",
                "mobile_phone_number": null,
                "profile_picture": null,
                "hourly_labor_charge": null,
                "is_active": true,
                "is_deleted": false,
                "created_at": "2026-02-18T15:40:19.000Z",
                "updated_at": "2026-02-18T15:40:19.000Z",
                "last_login_at": null
            },
            "business_unit": [],
            "created_at": "2026-03-03T19:49:57.182Z",
            "product_no": 4,
            "id": "undefined",
            "custom_fields": []
        }
    ],
    "total_records": 4,
    "current_page": 1,
    "total_pages": 1
}]