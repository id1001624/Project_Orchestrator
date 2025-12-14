# mission_05.py
# 學習 List (清單) 與 For Loop (迴圈)
# 目標：製作一個簡易的 Bug 追蹤清單

print("=== Bug Tracker System v1.0 ===")

# 1. [List] 建立一個空的清單 (用中括號 [])
# 這就像一個空的 Excel 表格
bug_list = [] 

while True:
    print(f"\n[Current Bugs: {len(bug_list)}]") # len() 可以算清單有幾個東西
    print("1. Report New Bug (新增)")
    print("2. Show All Bugs (列出)")
    print("3. Clear & Exit (清除並離開)")
    
    cmd = input("Command: ")

    if cmd == "1":
        # 2. [Append] 把資料加進清單
        new_bug = input("Describe the bug: ")
        bug_list.append(new_bug) # append 是 List 最常用的指令，意思是「追加」
        print(":: Bug saved to database.")

    elif cmd == "2":
        print(">> Listing all reported bugs:")
        print("-" * 20)
*** End Comment (truncated)