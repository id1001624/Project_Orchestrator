# mission_02.py
# 這是你的第一個互動程式

# 1. [Input] 讓電腦問問題，並把你的回答存進一個「變數(Variable)」裡
# 變數就像是一個箱子，這裡我們把箱子取名為 commander_name
commander_name = input("Identify yourself, Commander: ")

# 2. [Process] 這裡沒做什麼複雜處理，只是把資料存起來

# 3. [Output] 把箱子裡的東西拿出來，跟字串拼在一起印出來
# f-string (在字串前加 f) 是 Python 最強的拼字功能，用 {} 包住變數
print(f"Access Granted. Welcome back, {commander_name}.")

# --- 下面是簡單的計算機邏輯 ---

print("Initializing Simple Calculator protocol...")

# input 收到的東西預設是「文字(String)」，要用 int() 轉成「數字(Integer)」才能計算
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print(f"Result: {num1} + {num2} = {result}")
