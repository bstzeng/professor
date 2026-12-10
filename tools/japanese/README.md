# 關西自由行日文 產生器

`topics/japanese/`、`js/japanese-practice-data.js`、`data/topics.js` 裡 `// BEGIN japanese … // END japanese` 區塊全部由這裡產生，**不要直接編輯產生出來的檔案**。

```
python3 tools/japanese/build.py
```

| 檔案 | 內容 |
|---|---|
| `jpmark.py` | 日文標記語法 → 振假名 HTML、發音假名、羅馬拼音（語法說明在檔案開頭） |
| `lessons/m_a.py` … `m_f.py` | 27 課的內容（每課一個 dict：區塊 `body`、課末 `quiz`） |
| `practice_data.py` | 練習中心題庫：假名、外來語、聽音辨字、情境聽力、地名、句型模板 |
| `practice_build.py` | 產生練習中心頁與資料檔 |
| `build.py` | 主程式 |

前端：`js/japanese.js`（發音、振假名/拼音切換、測驗引擎、錯題本）、`js/japanese-practice.js`（練習中心、數字讀音產生器）。

發音只用瀏覽器內建語音（iPhone 的 Kyoko／Otoya），一律念假名讀音，不念漢字。
