import requests

print("====================================")
print("   AUTOMATED WEB SECURITY SCANNER")
print("====================================")

website = input("Enter website URL: ")

if not website.startswith("http://") and not website.startswith("https://"):
    website = "https://" + website

try:
    response = requests.get(website, timeout=10)
    print("\nHTTPS Security Check")
    print("----------------------------")

    if website.startswith("https://"):
        print("[SECURE] Website is using HTTPS")
    else:
        print("[WARNING] Website is not using HTTPS")

    print("\nWebsite Status:", response.status_code)
    print("\nSecurity Header Analysis")
    print("----------------------------")

    headers_to_check = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Content-Type-Options",
        "X-Frame-Options",
        "Referrer-Policy",
        "Permissions-Policy"
    ]

    for header in headers_to_check:
        if header in response.headers:
            print("[PRESENT] ", header)
        else:
            print("[MISSING] ", header)
            print("\nCORS Security Check")
    print("----------------------------")

    cors_header = response.headers.get("Access-Control-Allow-Origin")

    if cors_header:
        print("CORS Header:", cors_header)

        if cors_header == "*":
            print("[INFO] Wildcard origin is allowed")
        else:
            print("[INFO] Specific origin is configured")
    else:
        print("[INFO] CORS header not present")
        print("[NOTE] This is not necessarily a security issue.")

except requests.exceptions.RequestException as error:
    print("Error connecting to website:", error)