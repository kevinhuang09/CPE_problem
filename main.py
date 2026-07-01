import os
import requests

problem_numbers = []
with open("read.txt", 'r', encoding = "utf-8") as file:
    for line in file:
        a, b = line.strip().split()
        problem_numbers.append(int(a))
# print(list1)
# print(len(list1))
# # 40 題一星題題號清單
# problem_numbers = [
#     100, 10008, 10019, 10035, 10038, 10041, 10050, 10055, 10056, 10057,
#     10062, 10071, 10093, 10101, 10170, 10189, 10190, 10193, 10221, 10222,
#     10226, 10235, 10242, 10252, 10268, 10409, 10415, 10420, 10642, 10783,
#     10812, 10908, 10922, 10929, 10931, 11005, 11063, 11321, 11332, 11417,
#     11461, 12019, 272, 299, 494
# ]f download_uva_pdfs():
    output_dir = "CPE_1_Star_PDFs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print(f"開始下載至資料夾: {output_dir}...")

    for num in problem_numbers:
        volume = num // 100
        url = f"https://onlinejudge.org/external/{volume}/{num}.pdf"
        file_path = os.path.join(output_dir, f"{num}.pdf")
        
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                print(f"[成功] 題號 {num} 已下載")
            else:
                print(f"[失敗] 題號 {num} (Status: {response.status_code})")
        except Exception as e:
            print(f"[錯誤] 題號 {num}: {e}")

    print("\n下載完成！")

if __name__ == "__main__":
    download_uva_pdfs()