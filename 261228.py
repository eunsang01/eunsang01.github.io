# song = """동해물과 백두산이 마르고
# 닳도록

# 하느님이 보우하사
# 우리나라 만세.

# 무궁화 삼천리 화려 강산

# 대한 사람, 대한으로 
# 길이 보전하세."""
# print(song[34:36])
# print(song[72:74])

# song = """동해물과 백두산이 마르고
# 닳도록

# 하느님이 보우하사
# 우리나라 만세.

# 무궁화 삼천리 화려 강산

# 대한 사람, 대한으로 
# 길이 보전하세."""
# song2 = song[0:51] + song[73]
# print(song2)

# str1 = "파이썬, C언어, HTML/CSS, JAVA"
# logic1 = "파이썬" in str1
# print(logic1)
# logic2= "C#" in str1
# print(logic2)

# posion = "이 파이썬 문장에는 독이 있어!"
# print("독" in posion)
# print("약" not in posion)

# number = "12345678" 
# print("1" in number)

# message = "다른 연산자끼리 섞어쓰는 것도 가능해."
# print("연산자" in message[2:10])

# print("연산자" not in "정말 다양한 방법으로" + "연산자를 쓸 수 있어")

# string = "문자열 함수 & 문자열 함수"
# print(string.find("자열"))
# print(string.find("함수"))
# print(string.rfind("자열"))
# print(string.rfind("함수"))

# string = "HelloPython"
# number = "12345"
# print(string.isalpha())
# print(string.isnumeric())
# print(number.isalpha())
# print(number.isnumeric())

# bab = "국밥 컵밥 초밥 김밥 비빔밥"
# print("가장 앞에 있는 밥은 " + str(bab.find("밥")) + "번째!")
# print("가장 뒤에 있는 밥은 " + str(bab.rfind("밥")) + "번째!")

# eng = "FunnyPython"
# kor = "신나는파이썬"
# blank = "B L A N K"
# print(eng.isalpha())
# print(kor.isalpha())
# print(blank.isalpha())

# num = "20240505"
# date = "2024.05.05"
# print(num.isnumeric())
# # print(date.isnumeric())

# message = "강낭콩 옆 빈 콩짝지는 완두콩 깐 빈 콩깍지고 완두콩 옆 빈 콩깍지는 강낭콩 깐 빈 콩깍지다."
# print("첫번째 완두콩은 " + str(message.find("완두콩")) + "번쨰에 있습니다.")
# print("두번째 완두콩은 " + str(message.rfind("완두콩")) +"번쨰에 있습니다." )

# message = "강낭콩 옆 빈 콩깍지는 완두콩 깐 빈 콩깍지고 완두콩 옆 빈 콩깍지는 강낭콩 깐 빈 콩깍지다."
# idx1 = message.find("완두콩")
# idx2 = message.find("고") 
# idx3 = message.rfind("강낭콩")
# idx4 = message.rfind("다")
# print(message[idx1:idx2])
# print(message[idx3:idx4])

# email = input("이메일을 입력해주세요 : ")
# idx1= email.find("@")
# print("이 이메일의 아이디는 ", email[:idx1]+ "입니다.")

# string = "문자열_함수는_참_다양해요"
# split_string = string.split("_")
# print(split_string)
# string = string.replace("다양해", "멋져")
# print(string)

# string = "Python Upper Lower"
# print(string.upper())
# print(string.lower())

# dessert = "초코케이크 녹차마카롱 모카라떼"
# cake, macaron, coffee = dessert.split(" ")
# print("[오늘 먹을 간식 목록]")
# print("케이크 :", cake)
# print("마카롱 :", macaron)
# print("커피 :", coffee)

# n1, n2 = input("int 둘 입력 : ").split()
# print(n1)
# print(n2)
# print(n1 + n2)
# print(int(n1)+int(n2))

# a, b, c=input("알파벳 셋 입력 : ").split()
# print(c,b,a,sep=" ")

# r1, r2 = input("float 둘 입력 : ").split()
# r1 = float(r1)
# r2 = float(r2)
# print(r1*r2)

# message = """대공원에 봄 벚꽃 놀이는
# 낮 봄 벚꽃 놀이보다
# 밤 봄 벚꽃 놀이니라."""
# # print(message.replace("벚꽃", "개나리"))

# win = "WindowXP"
# update = win.replace("XP","11")
# print(update + "로 업데이트 됐습니댜.")

# japangi = """이 자판기 안에는
# 포도맛 사이다,
# 포도맛 쥬스,
# 포도맛 슬러쉬
# 가 있습니다."""
# taste = input("무슨 맛 자판기로 바꿀까요 : ")
# print(japangi.replace("포도", taste))

# message = input ("영어로 문장을 적어주세요 : ")
# print(message.upper())
# print(message.lower())

# message = "abcD 1234 ..@@ !!!"
# trans = message.upper()
# print(trans)

# phone = input("전화번호 입력 : ")
# num1, num2, num3 = phone.split("-")
# print(num1)
# print(num2)
# print(num3)

jpg= input