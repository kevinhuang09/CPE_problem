import os
from PyPDF2 import PdfWriter

source_folder = "one_star"
output_filename = "two_star.pdf"

# 1. 取得資料夾內所有 pdf 檔案並排序
# 排序是為了確保 10000.pdf 在 10001.pdf 前面
pdf_files = [f for f in os.listdir(source_folder) if f.endswith('.pdf')]
pdf_files.sort() 

if not pdf_files:
    print(f"在 {source_folder} 沒找到任何 PDF 檔案。")
else:
    merger = PdfWriter()

    print(f"開始合併 {len(pdf_files)} 個檔案...")
    
    for filename in pdf_files:
        file_path = os.path.join(source_folder, filename)
        try:
            # 將 PDF 加入合併器
            merger.append(file_path)
            print(f"已加入: {filename}")
        except Exception as e:
            print(f"跳過損壞的檔案 {filename}: {e}")

    # 2. 寫出最終結果
    with open(output_filename, "wb") as output_file:
        merger.write(output_file)
    
    merger.close()
    print(f"\n合併完成！已生成: {output_filename}")