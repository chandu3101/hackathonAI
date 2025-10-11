import requests
import json
def callLocalApi(answer: dict) :
# API endpoint
    url = "http://localhost/api/AssetsAgent"

    # ✅ Headers (copied directly from your cURL)
    headers = {
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
        "Content-Type": "application/json; charset=UTF-8",
        "Origin": "http://localhost",
        "Referer": "http://localhost/",
        "X-Requested-With": "XMLHttpRequest",
        "x-csrf-token": "de0d81ca-7f9b-4d79-8221-771814599be1",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        "sec-ch-ua": '"Brave";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "Sec-GPC": "1"
    }

    # ✅ Cookies (converted from your -b flag)
    cookies = {
        "X-CSRF-Token": "de0d81ca-7f9b-4d79-8221-771814599be1",
        "amp_custom_login_url": "",
        "amp_default_language": "en",
        "amp__organization_bksj8wcw80smt": "cew7mjzac57so",
        "amp__Company_d5oyz36kne5c8": "bthh3ystqook",
        "jwt": "eyJhbGciOiJSUzUxMiIsImtpZCI6Ii00MzI4MjY0NjI1NjE0MzEwMzU3IiwidHlwIjoiSldUIn0.eyJuYW1laWQiOiI2OGVhNGIyNWIxMjQxMjMyMzRjMTg0OWUiLCJjaWQiOiJhbXBkZW1vIiwibmJmIjoxNzYwMTg1MzQwLCJleHAiOjE3NjAyMjg1NDAsImlhdCI6MTc2MDE4NTM0MCwiaXNzIjoiaHR0cDovL2xvY2FsaG9zdCIsImF1ZCI6Imh0dHA6Ly9sb2NhbGhvc3QifQ.TH_BX90wCfYbFQ6Cj1lH-026fClyoSnA5l-rMBnbr0-drZ7GdTh9SH0WX99oe2od3usGsXAIiimNKbQ_Y5beskEjtlTM_Gqsc9AyU6WLT4LIGCWUHU_D_dmUvTrdfLcqJ_0Rrz91MqJmr5_fQL6kvU_1h-lSW9haIkdsJmwl7L7z3uYT27OsQ2WMaZ-rdnIoG5pXEvkMsCFwNoUlnRqA_v6R4oMDh7a2D5bWpZ4LSLbhpVuGZtOUvvTRFJTOThwulbCG_LC_cAyNr_HNzW2GzQ2Zgs0n0Q6EYxCb_cIy4zZ4iEiUL5Z8_5TR834iD3VLOLJKxgwV-fttT59onmJbt3gHmlI00RfGyAHmZkzP26wirNAEVH-HaaELqBiUYysYJYfuazXQJUYhjeWxyrUbP9puULfBv5TY47C3WhLa8Y9hfvBhI7WvJsF1hpytg5C7nmy9tON_umn-Lf8rqYX7uDMXJgZoE5SU5_5ge67vOv0ZCe2U1K4gcFtVyTaFHLBccggA-7myUpBgoovagtqfxrDy5yNvGp7hZwiHirtHuRkC3sBbsw2evn8fDsB5QeoEeLAIkaKkuwQAcPH4s7_61rjjY5e1JkPxOFguwLXWiVtUOS1zYpQo9S7TSYNTjbmboXAwxnU8FnOwJv303rVnmExh8gofPluhz5LlvR3vU-bXigz84gQF04SXTpxUxM0qnxeuOHN_SGw34P_BWyCI6IgsakkpIJGCQY8d9Gk12Sc_dIyl1ggjH4cUNxJCkZIsvte_EzO5yGuYD3scOmx1OWU0NgNyXnSDOj93tZbos-ltidhZKs9Sxor8oqIilLZOvPOaY22AhWlfT1YYZD_CNGKVQ5G_dl9hLH-F6qAGYqN8w4hygtOAmUNUkJA9EDnUXPJq-addxkWVp4hyaaOZs3RwVknkUq89by_BMNInMN1a_2V0V0jF-TkP4eFu_vHFDhmHQx4XOSs5Qjzz8dpDizSYFZM_xVOB5EQuaqaH0QM_5z9umSEvbkspi60c8STXYvU705s6GdikadXclw83RFE1UiHp-qy2ZjiSL5di8pq8GYY01cpLYiXAKISqI6JSillOKIhmfZ8ySknIlGV_fAVf_htvslKq4s5uq55ggvFZN3b4d3FXYJfEPHrGf-g573cuKa4306vrxh0oukFaSj6I9Z_67DZ0wzVwHSS7cahMyd4M-uS9AWOf4Wwvlz4R5TsIqVN4XQC9S3XVIAXixyjh2XF5siAdjy6AUnrBbDXV0akvs9Bbjmtbe7qAzWlPW8maZgTARam500Yw2puWZMoHdneE-UK8GVep6rp0RVr1LmpWMGjQRy4HXpQFkarn3pXl8XbKLG7n0p8pKxvdhw",
        ".ASPXAUTH": "A707B1CAB92C05D361E0B19B645942ED638C535D5D9A3592C7B82D3DE1AB14AAF40CE111F4FFEA5FF30360B5FF399005FE040F8E4FCD5E712DEE572DFC1E57D3FF6AF6A82CB041A82369E4FB7E9E1C3461648E11"
    }

    # ✅ Request body (you can modify 'answer' dynamically)
    payload = {
        "page": 0,
        "pageSize": 15,
        "sort": "id",
        "ascending": False,
        "search": "",
        "filters": [],
        "condition": False,
        "format": 4,
        "startdate": "",
        "enddate": "",
        "folder": {
            "sort": ["id"],
            "viewindex": -1,
            "name": "New Deals",
            "atdata": "new",
            "apidata": {}
        },
        "additionalsearchcolumns": [],
        "state": 1,
        "fromdate": "",
        "todate": "",
        "userid": 663,
        "modern": True,
        "answer": answer
    }

    # ✅ Send POST request
    response = requests.post(url, headers=headers, cookies=cookies, json=payload)

    # ✅ Check response
    if response.status_code == 200:
        data = response.json()
        return data
        # print("✅ API Response:")
        # print(json.dumps(data, indent=2))
    else:
        print(f"❌ Error {response.status_code}: {response.text}")
