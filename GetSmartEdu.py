# Get SmartEdu Books（https://www.smartedu.cn/）

import requests,json,time
import urllib.parse


# Set Headers（Get it from Edge/Chrome Developer Tools -> Network -> Headers -> Request Headers）
# There are two methods to load headers:
# Method 1: Load headers from a json file(recommend)
with open("headers.json","r") as f:
    headers = json.load(f)

# Method 2: Load headers from a Dictionary Object
# headers = {...}


# Set Cookies（Get it from Edge/Chrome Extension namded Cookie-Editor -> Export -> JSON）
# There are also two methods to load cookies_json:
# Method 1: Load cookies_json from a json file(recommend)
with open("cookies.json","r") as f:
    cookies = json.load(f)

# Method 2: Load cookies_json from a string
# cookies_json = """..."""
# cookies = json.loads(cookies_json)

cookies = {cookie["name"]: cookie["value"] for cookie in cookies}           # Only keep key named "name" and value named "value" in a new Dictionary Object

# This list stores all urls of pdf files(URLs typically follow the pattern: `https://rx-ndr-private.ykt.cbern.com.cn/edu_product/... .pdf)
downloaded_files = [
    ...
]

publisher = "教育科学出版社"        # The publisher of the books
date = time.strftime("%Y-%m-%d", time.localtime())       # Automatically retrieves the download date


for url in downloaded_files:
    time.sleep(1)
    response = requests.get(url, headers=headers, cookies=cookies)

    filename = urllib.parse.unquote(urllib.parse.unquote(url.split('/')[-1]))

    filename = f"{filename.split('_')[0][-2:]}-{filename.split('_')[2]}"            # This line requires modification according to the filename format
    filename = f"{filename}【{publisher}】（{date}）"
    
    
    if response.status_code == 200:
        with open(f"{filename}.pdf", "wb") as f:
            f.write(response.content)
        print(f"Successfully Downloaded {filename}")
    else:
        print(f"Failed to Download {filename}")

