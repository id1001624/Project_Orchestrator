# mission_04.py
# 學習 While Loop (無限迴圈) 與 If/Else (邏輯判斷)
# 目標：做一個不會自動關閉的控制台

import sys  # 引入系統模組，用來強制結束程式

print("=== Cipher's Command Terminal v1.0 ===")

# while True 代表「條件永遠為真」，也就是「無限迴圈」
# 除非我們在裡面執行 break，否則它永遠不會停
while True:
    print("\n[MENU] 1. Calculator | 2. System Check | 3. Exit")
    choice = input("Cipher@Terminal:~$ ") # 模擬駭客的指令提示字元

    # === 邏輯判斷區 ===
    
    if choice == "1":
        # 如果選 1，執行計算機邏輯
        print(">> Launching Calculator...")
        try:
            n1 = int(input("  Number A: "))
            n2 = int(input("  Number B: "))
            # 這裡改成除法，讓我們有機會測出「除以零」
            print(f"  Result: {n1} / {n2} = {n1 / n2}")
        except ValueError:
            print("  ⚠️ Error: Not a number!")
        except ZeroDivisionError:
            print("  ⚠️ Error: Cannot divide by ZERO! (抓到除以零錯誤了)")

    elif choice == "2":
        # 如果選 2，印出一行系統狀態
        print(">> System Status: GREEN. All agents ready.")

    elif choice == "3":
        # 如果選 3，執行 break (打破迴圈)
        print(">> Shutting down. Goodbye, Commander.")
        break  # 跳出 while 迴圈

    else:
        # 如果輸入 1,2,3 以外的東西
        print(f">> Unknown command: '{choice}'. Please select 1-3.")

print("=== Session Terminated ===")
