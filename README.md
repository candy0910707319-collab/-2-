# 簡易會員系統 (Simple Member System)

這是「1132 Web 程式設計」第 2 次小考的作業專案。本系統是一個運用 Python Flask 框架開發的網頁應用程式，採用 JSON 檔案作為資料儲存方式，模擬無狀態的 Web 請求流程。

## 系統功能 (Features)

*   **註冊功能 (Register)**：提供使用者建立新帳號，並驗證輸入資料（包含密碼長度、電話格式及信箱格式等）。
*   **登入功能 (Login)**：驗證使用者信箱與密碼，成功後導向個人歡迎頁面。
*   **歡迎頁面 (Welcome)**：顯示登入者的基本資料。
*   **會員清單 (User List)**：列表顯示目前系統中的所有會員資訊（基於隱私，密碼不會顯示，電話號碼部分遮蔽）。
*   **自訂錯誤頁面 (Error Page)**：處理系統中的驗證錯誤或操作異常，並給予明確的錯誤提示。

## 技術與工具 (Tech Stack)

*   **後端**：Python 3, Flask
*   **前端**：HTML5, Jinja2 模板引擎, [Pico CSS](https://picocss.com/) (輕量級無 class 樣式框架)
*   **資料儲存**：JSON (`users.json`) - 系統首次執行時會自動初始化並建立預設管理員帳號 (`admin`)。

## 專案結構 (Project Structure)

```text
project/
├── app.py               # 應用程式主程式與路由邏輯
├── requirements.txt     # Python 套件依賴清單
├── README.md            # 專案說明文件
├── .gitignore           # Git 忽略檔案設定
├── LICENSE              # 開源授權設定
├── templates/           # HTML 樣板資料夾
│   ├── base.html        # 基礎樣板 (共用 Header/Footer)
│   ├── index.html       # 首頁
│   ├── register.html    # 註冊頁
│   ├── login.html       # 登入頁
│   ├── welcome.html     # 歡迎頁
│   ├── users.html       # 會員清單頁
│   └── error.html       # 錯誤訊息頁
└── static/              
    └── css/
        └── style.css    # 自訂 CSS 樣式
```

## 如何執行 (How to Run)

1. 確保已經安裝 Python (建議 3.10+)。
2. 安裝相依套件：
   ```bash
   pip install -r requirements.txt
   ```
3. 啟動 Flask 伺服器：
   ```bash
   python -m flask --debug run
   ```
4. 在瀏覽器中開啟 `http://127.0.0.1:5000` 即可檢視與操作系統。
