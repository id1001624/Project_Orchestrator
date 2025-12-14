# mission_03.py
# 學習 Exception Handling (例外處理) - 讓程式不會崩潰

print("Initializing Robust Calculator...")

try:
    # 1. 嘗試執行危險的動作 (可能被亂輸入的地方)
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    # 如果上面那兩行出錯，程式會直接跳到 except，不會執行下面這行
    result = num1 + num2
    print(f"Result: {result}")

except ValueError:
    # 2. 如果抓到了 ValueError (數值錯誤)，就執行這裡
    # 這叫 Graceful Degradation (優雅降級)
    print("⚠️ Error: Commander, inputs must be NUMBERS only! (偵測到非數字輸入)")

except Exception as e:
    # 3. 抓其他所有未知的錯誤 (譬如除以 0)
    print(f"⚠️ Critical Error: Something went wrong. Details: {e}")

print("System Standby. (程式活著結束了)")
