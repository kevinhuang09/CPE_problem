import os
import shutil

# --- 設定路徑 ---
source_folder = "CPE_Full_Question_Bank"  # 你的原始題庫資料夾
target_folder = "one_star"               # 目標資料夾
txt_file = "read.txt"                    # 包含編號的清單檔案

# 確保目標資料夾存在
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 1. 讀取 read.txt 中的題目編號
problem_numbers = []
try:
    with open(txt_file, 'r', encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if parts:
                # 假設編號在第一欄，並轉為字串方便比對檔名
                problem_numbers.append(parts[0])
except FileNotFoundError:
    print(f"錯誤：找不到 {txt_file}")
    exit()

# 2. 掃描本地資料夾並複製檔案
print(f"開始從 {source_folder} 挑選題目...")

found_count = 0
# 遍歷原始資料夾中的所有檔案
for filename in os.listdir(source_folder):
    # 檢查檔名是否以清單中的編號開頭 (例如 "10000.pdf" 或 "10000.cpp")
    # 這裡使用 split('.') 來精確抓取主檔名
    main_name = filename.split('.')[0]
    
    if main_name in problem_numbers:
        src_path = os.path.join(source_folder, filename)
        dst_path = os.path.join(target_folder, filename)
        
        # 執行複製
        shutil.copy2(src_path, dst_path)
        print(f"已複製: {filename}")
        found_count += 1

print(f"\n任務完成！共挑選並複製了 {found_count} 個檔案到 /{target_folder}。")