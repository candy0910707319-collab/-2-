import json
import os
import re
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
JSON_FILE = 'users.json'

def init_json_file(file_path: str) -> None:
    """初始化 users.json 檔案，如果不存在則建立預設帳號"""
    if not os.path.exists(file_path):
        default_data = {
            "users": [
                {
                    "username": "admin",
                    "email": "admin@example.com",
                    "password": "admin123",
                    "phone": "0912345678",
                    "birthdate": "1990-01-01"
                }
            ]
        }
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, ensure_ascii=False, indent=2)
        except OSError:
            pass

def read_users(file_path: str) -> dict:
    """讀取 users.json 檔案的資料"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"users": []}
    except json.JSONDecodeError:
        return {"users": []}

def save_users(file_path: str, data: dict) -> bool:
    """將資料寫入 users.json 檔案"""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False

def validate_register(form_data: dict, users: list) -> dict:
    """驗證註冊表單資料"""
    username = form_data.get("username", "").strip()
    email = form_data.get("email", "").strip()
    password = form_data.get("password", "")
    phone = form_data.get("phone", "").strip()
    birthdate = form_data.get("birthdate", "").strip()

    if not username or not email or not password or not birthdate:
        return {"success": False, "error": "帳號、Email、密碼、出生日期為必填欄位"}

    if "@" not in email or "." not in email:
        return {"success": False, "error": "Email 格式錯誤"}

    if phone:
        if len(phone) != 10 or not phone.startswith("09") or not phone.isdigit():
            return {"success": False, "error": "電話格式錯誤，必須為 10 碼數字且開頭為 09"}

    if not (6 <= len(password) <= 16):
        return {"success": False, "error": "密碼長度需介於 6 到 16 字元之間"}

    for user in users:
        if user.get("username") == username:
            return {"success": False, "error": "帳號已被註冊"}
        if user.get("email") == email:
            return {"success": False, "error": "Email 已被註冊"}

    return {"success": True, "data": {
        "username": username,
        "email": email,
        "password": password,
        "phone": phone,
        "birthdate": birthdate
    }}

def verify_login(email: str, password: str, users: list) -> dict:
    """驗證登入資訊"""
    for user in users:
        if user.get("email") == email and user.get("password") == password:
            return {"success": True, "data": user}
    return {"success": False, "error": "Email 或密碼錯誤"}

@app.template_filter('mask_phone')
def mask_phone(phone: str) -> str:
    """過濾器：將電話號碼中間 4 碼隱藏為 *"""
    if not phone or len(phone) != 10:
        return phone
    return f"{phone[:4]}****{phone[-2:]}"

@app.template_filter('format_tw_date')
def format_tw_date(date_str: str) -> str:
    """過濾器：將 YYYY-MM-DD 轉換為民國年格式，如民國 79 年 1 月 1 日"""
    if not date_str:
        return ""
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        rocyear = dt.year - 1911
        return f"民國 {rocyear} 年 {dt.month} 月 {dt.day} 日"
    except ValueError:
        return date_str

init_json_file(JSON_FILE)

@app.route('/')
def index():
    """首頁"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register_route():
    """註冊功能"""
    if request.method == 'POST':
        users_data = read_users(JSON_FILE)
        users_list = users_data.get("users", [])
        
        form_data = {
            "username": request.form.get("username", ""),
            "email": request.form.get("email", ""),
            "password": request.form.get("password", ""),
            "phone": request.form.get("phone", ""),
            "birthdate": request.form.get("birthdate", "")
        }
        
        result = validate_register(form_data, users_list)
        if result["success"]:
            users_list.append(result["data"])
            users_data["users"] = users_list
            save_users(JSON_FILE, users_data)
            return redirect(url_for('login_route'))
        else:
            return redirect(url_for('error_route', message=result["error"]))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login_route():
    """登入功能"""
    if request.method == 'POST':
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        
        users_data = read_users(JSON_FILE)
        users_list = users_data.get("users", [])
        
        result = verify_login(email, password, users_list)
        if result["success"]:
            return redirect(url_for('welcome_route', username=result["data"]["username"]))
        else:
            return redirect(url_for('error_route', message=result["error"]))
            
    return render_template('login.html')

@app.route('/welcome/<username>')
def welcome_route(username):
    """歡迎頁"""
    users_data = read_users(JSON_FILE)
    users_list = users_data.get("users", [])
    
    user_info = None
    for user in users_list:
        if user.get("username") == username:
            user_info = user
            break
            
    if not user_info:
        return redirect(url_for('error_route', message="找不到該使用者資料"))
        
    return render_template('welcome.html', user=user_info)

@app.route('/users')
def users_list_route():
    """會員清單"""
    users_data = read_users(JSON_FILE)
    users_list = users_data.get("users", [])
    return render_template('users.html', users=users_list)

@app.route('/error')
def error_route():
    """統一錯誤頁"""
    message = request.args.get('message', '發生未知的錯誤')
    return render_template('error.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)
