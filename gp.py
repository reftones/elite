import requests
import sys

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.111 Safari/537.36"
AUTH_URL = "https://auth.roblox.com/v2/logout"

class Deleter:
    def __init__(self, cookie):
        self.cookie = cookie

    def delete_asset(self, asset_id):
        url = "https://www.roblox.com/asset/delete-from-inventory"
        data = {"assetId": asset_id}
        requests.post(url, data=data, headers=Info.get_headers(self.cookie), cookies=Info.get_cookies(self.cookie))
        print("Item deleted")

    def delete_gamepass(self, pass_id):
        url = "https://www.roblox.com/game-pass/revoke"
        data = {"id": pass_id}
        requests.post(url, data=data, headers=Info.get_headers(self.cookie), cookies=Info.get_cookies(self.cookie))
        print("Gamepass deleted")

class Info:
    @staticmethod
    def get_user_id(cookie):
        url = "https://users.roblox.com/v1/users/authenticated"
        resp = requests.get(url, headers=Info.get_headers(cookie), cookies=Info.get_cookies(cookie))
        return resp.json()["id"]

    @staticmethod
    def get_info_request_url(type_, id_):
        if type_ == "gamepass":
            return f"https://apis.roblox.com/game-passes/v1/game-passes/{id_}/product-info"
        elif type_ == "asset":
            return f"https://economy.roblox.com/v2/assets/{id_}/details"
        raise ValueError("Invalid type")

    @staticmethod
    def get_info(id_, type_):
        url = Info.get_info_request_url(type_, id_)
        resp = requests.get(url).json()
        return [resp["ProductId"], resp["Creator"]["Id"], resp["PriceInRobux"]]

    @staticmethod
    def get_xsrf(cookie):
        resp = requests.post(AUTH_URL, headers={"User-Agent": USER_AGENT}, cookies=Info.get_cookies(cookie))
        return resp.headers.get("x-csrf-token", "")

    @staticmethod
    def get_headers(cookie):
        return {"X-CSRF-TOKEN": Info.get_xsrf(cookie)}

    @staticmethod
    def get_cookies(cookie):
        return {".ROBLOSECURITY": cookie}

    @staticmethod
    def get_roblox_username(user_id):
        try:
            resp = requests.get(f"https://users.roblox.com/v1/users/{user_id}")
            return resp.json().get("name", "Unknown")
        except:
            return "Unknown"

    @staticmethod
    def get_balance(cookie):
        try:
            uid = Info.get_user_id(cookie)
            url = f"https://economy.roblox.com/v1/users/{uid}/currency"
            resp = requests.get(url, headers=Info.get_headers(cookie), cookies=Info.get_cookies(cookie))
            return resp.json().get("robux", 0)
        except:
            return 0

    @staticmethod
    def get_gamepass_name(pass_id):
        try:
            resp = requests.get(f"https://apis.roblox.com/game-passes/v1/game-passes/{pass_id}/details")
            return resp.json().get("name", "No name")
        except:
            return "Name not found"

class Buyer:
    def __init__(self, cookie):
        self.cookie = cookie

    def buy(self, delete, id_, type_):
        product_info = Info.get_info(id_, type_)
        product_id, seller_id, price = product_info
        data = {"expectedCurrency": 1, "expectedPrice": price, "expectedSellerId": seller_id}
        url = f"https://economy.roblox.com/v1/purchases/products/{product_id}"
        resp = requests.post(url, data=data, headers=Info.get_headers(self.cookie), cookies=Info.get_cookies(self.cookie))
        print(resp.content)
        if delete:
            if type_ == "gamepass":
                Deleter(self.cookie).delete_gamepass(id_)
            elif type_ == "asset":
                Deleter(self.cookie).delete_asset(id_)

def main():
    COOKIE = "CAEaBBAEGAEiHAoEZHVpZBIUMTM3NjMzMzMyNzMzMzgzMTc3MjQoAw.iHMi_PJWZEHwpO8CHGsN9rE_2FfTe-F2c7COJ5CVGwBappyQMTHYjMsy5ZZyiFImAv_O9e3Xut14HUJAUgxiQUkIeW2vk-m0IWTolm0tp_NXYD5HQICW7kFgI1CYp-ecTgUYj5h64RjdwgLDcZqvc1HPTpaeNK3BdsUzhxDV5R-u3oMMWzYyC6ES-LiI82ppPTTeh-FyTYFJPZAlxWco6vErZx0Wd3oNXQSP7c_gKZgGL_mEM6hAlYl3J-fiVf0EX0jkPB1rjgtJLAeF2h8UZY3xKeNCgDZXKgmXwshYgebItsfl7yKhymsoNt9GyUYVbBbm_wpUqEZl5S3tUx4iRlL22Z8aoDBtuNf4Sc7u0TDMEWMG7oKYPy0qWZt5WVo_VKcraRBIApNYdihZRZcWcJZiu0Ze1Zi-zUS3UvNewKgcNe_vjh0zaByK4Dp_Dg8u7uhzvF2Hh-VI9eXiZdssoP2s8d_BEzftgg2Fa6Lb6gr7R8iWtAvP_upENntcmW5hteFElUGV6VBvbJTTpeAwNe2Mqvmma497uUTNYd_O5qS5K9yJY_s4qGFP5-CyYHvEhgUk9GRh_otSUkTTdmz-s78NnMoxvP1Qs6jODtfQr3kWTAFeXsdeHc6eRslnyEHETJ-P6Zm29nErZqYO0_ZQbUbTqh2x5XvuJP_hE8pr-cGTaRkRv8LixQvwMpRF1HiVqYsUWREr2AZKy8q6Geje1YybGr0CKEbk3zFXczoGbtBWKDEipt43lLGQzK_SlClUvFJ5qkx3lQb6AtlFibwIAFbWlUiqAJvvxY-ZgBH8YzJ_Zbn0eBC9sMu9DpNDXQtAt6XhC612tmdoFnpFglP2Pa6YuTFI-lu8xmO1G69SPScvmaZ4PRwud5yD0oR00aPBL7_lsfhmEh7AqFAkR_ySg94P4zp3prryOXjkWxe2jfg.ZqoDSGML-UGmWQ8ZwJDa2mHpyNs"

    if not COOKIE or COOKIE == "YOUR_COOKIE_HERE":
        print("Set your .ROBLOSECURITY cookie in the COOKIE variable.")
        return

    if len(sys.argv) > 1:
        try:
            pass_id = int(sys.argv[1])
        except ValueError:
            print("ID must be a number.")
            return
    else:
        try:
            pass_id = int(input("Enter gamepass id: "))
        except ValueError:
            print("ID must be a number.")
            return

    try:
        product_info = Info.get_info(pass_id, "gamepass")
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    product_id, seller_id, price = product_info
    creator_name = Info.get_roblox_username(seller_id)
    balance = Info.get_balance(COOKIE)
    pass_name = Info.get_gamepass_name(pass_id)

    print("\n" + "=" * 40)
    print(f"Game Pass ID     : {pass_id}")
    print(f"Name             : {pass_name}")
    print(f"Creator          : {creator_name} (ID: {seller_id})")
    print(f"Price            : {price} Robux")
    print(f"Your balance     : {balance} Robux")
    print("=" * 40)
    confirm = input("Confirm purchase? (y/n): ").strip().lower()

    if confirm == "y":
        Buyer(COOKIE).buy(True, pass_id, "gamepass")
        print("Purchase completed.")
    else:
        print("Cancelled.")

if __name__ == "__main__":
    main()