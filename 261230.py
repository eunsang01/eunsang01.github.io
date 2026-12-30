# file= input("파일명을 입력해주세요 : ")
# file2 = file.replace("jpg", "png")
# print(file, "파일을", file2, "파일로 변경했습니다.")

# message= "Hello, Python! Hello, String!"
# print(message.upper())
# print(message.lower())

# string = "이 문장안에 있는 글자의 수는 몇개일까요?"
# print(len(string))

# string = "파이썬 {0}번 복습하기".format(10)
# print(string)

# string2 = f"문자열도 {10:8.2f}번 복습하기"
# print(string2)

# tips = "lens 함수로 문자열의 갯수를 세봅시다."
# print(len(tips))
# number = 15335
# print(len(number))

# year = input("태어난 해를 입력해주세요 : ")
# month = input("태어난 월을 입력해주세요 : ")
# day = input("태어난 일을 입력해주세요 : ")
# date = "{0}년 {1}월 {2}일".format(year, month, day)
# print("당신의 생일은 "+date + "입니다. Happy Birthday!")

# num1 = f'{10}/{20}'
# num2 = f'[{10.10}/{20.20}]'
# print(num1)
# print(num2)

# pi = 3.14
# num3 = f'[{pi:4.1f}/{pi:010.0f}]'
# print(num3)

# str1 = "Python"
# str2 = f'[{str1:10s}/{str1:010s}]'
# print(str2)

# movie = input("영화 제목을 입력하세요: ")
# year = input("개봉 연도를 입력하세요: ")
# actor = input("주연 배우를 입력하세요: ")
# data = "{}은(는) {}년에 개봉한 {} 주연의 영화입니다.".format(movie, year, actor)
# print(data)

# id = input("아이디를 입력해주세요(6글자 이상): ")
# id2 = id[0:3]
# print("암호화된 아이디 :"+id2+**5)

# movie = input("영화 제목을 입력하세요: ")
# year = input("개봉 연도를 입력하세요: ")
# actor = input("주연 배우를 입력하세요: ")
# data =f"{movie}은(는) {year}년에 개봉한 {actor} 주연의 영화입니다."
# print(data)

# num1 = int(input("첫 번째 숫자 입력 : "))
# num2 = int(input("두 번째 숫자 입력 : "))
# print(f"num1 + num2 ={num1 +num2}")
# print(f"num1 - num2 = {num1 - num2}")
# print(f"num1 * num2 = {num1 * num2}")
# print(f"num1 / num2 = {num1 /num2:.2f}")

# number = int(input("숫자를 입력해주세요 : "))
# print(f"{number + 50}")
# print(f"{number - 50}")
# print(f"{number * 50}")
# print(f"{number / 50 :.3f}")

# w1 = 3 
# w2 = 4
# h = 5
# print(f"사다리꼴의 넓이는 ({w1} + {w2}) * {h} / 2 = {(w1 + w2) * h /2}")

# num1 = int(input("첫 번째 숫자 입력 : "))
# num2 = int(input("두 번째 숫자 입력 : "))
# print(f"num1//num2 = {num1//num2}")
# print(f"num1%num2 = {num1 %num2}")
# print(f"num1 ** num2 = {num1 ** num2}")


# num =int(input("숫자를 입력하세요 : "))
# print(f"{num //4}")
# print(f"{num %4}")
# print(f"{num**4}")

# kg = int(input("몸무게(kg)를 입력하세요 : "))
# m = float(input("키(m)를 입력하세요 : "))
# print(f"BMI 지수는 {kg/(m**2):.2f}")

# sec = int(input("초 입력 : "))
# min = sec//60
# sec = sec%60
# hour = min//60
# min = min %60
# day = hour//24
# hour = hour %24
# print(f"{day}일{hour}시간{min}분{sec}초")

price = int(input("물건의 가격을 입력합니다 : "))
left = 1000 - price
left1 = left / 500
left2 = 