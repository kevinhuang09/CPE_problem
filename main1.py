import os
import requests
import re
import time

def get_all_problem_ids():
    """從 star.php 抓取所有題號 (改用 Regex 提高相容性)"""
    url = "https://par.cse.nsysu.edu.tw/~advprog/star.php"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, headers=headers)
        response.encoding = 'utf-8'
        html_content = response.text
        
        # 尋找網頁中所有 3 到 5 位數的數字 (UVa 題號範圍)
        # 我們找跟在某些關鍵字或符號後面的數字
        raw_ids = re.findall(r'>(\d{3,5})<', html_content)
        
        # 轉換為整數並去重排序
        problem_ids = sorted(list(set(int(pid) for pid in raw_ids)))
        return problem_ids
    except Exception as e:
        print(f"抓取清單時發生錯誤: {e}")
        return []

def download_uva_pdfs():
    print("正在從 star.php 讀取題目清單...")
    problems = get_all_problem_ids()
    
    if not problems:
        print("❌ 依舊找不到題目，請檢查網路連線或該網頁是否可正常開啟。")
        return

    print(f"✅ 成功找到 {len(problems)} 個題目！")

    output_folder = "CPE_Full_Question_Bank"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    headers = {'User-Agent': 'Mozilla/5.0'}
    
    for pid in problems:
        volume = pid // 100
        pdf_url = f"https://onlinejudge.org/external/{volume}/{pid}.pdf"
        file_name = os.path.join(output_folder, f"{pid}.pdf")

        if os.path.exists(file_name):
            continue

        try:
            print(f"正在下載 {pid}...", end=" ", flush=True)
            res = requests.get(pdf_url, headers=headers, timeout=15)
            
            if res.status_code == 200:
                with open(file_name, 'wb') as f:
                    f.write(res.content)
                print("✅")
            else:
                print(f"❌ (HTTP {res.status_code})")
            
            time.sleep(0.2) # 稍微停頓
            
        except Exception as e:
            print(f"⚠️ {pid} 下載失敗: {e}")

    print(f"\n✨ 全部完成！檔案儲存在: {os.path.abspath(output_folder)}")

if __name__ == "__main__":
    download_uva_pdfs()