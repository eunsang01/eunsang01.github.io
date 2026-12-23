# r=int(input("반지름을 입력하세요: "))
# pi=3.14
# print("원의 넓이는", r*r*pi)
# print(f'원의 둘레길이는 {r*2*pi:.1f}')

# a=int(input("윗변을 입력하세요: "))
# b=int(input("밑변을 입력하세요: "))
# h=int(input("높이를 입력하세요: "))
# print(f'사다리꼴의 넓이는 {(a+b)*h/2:.1f}')

# str1 = "파이썬"
# str2 = "참 쉽다"
# str3 = str1 + "," + str2 + "!!"
# print(str3)

# str1 = "파이썬 Lvup! "
# str2 = str1 * 3
# print(str2)

# sweat = '달디'
# sweat2 = sweat*10
# number = 255
# message = sweat2 + ' ' + '단 밤양갱' + str(number) + '개'
# print(message)

# line = "="*20
# header = "밤양갱 대박 세일"
# footer = "놓치지 마세요!"
# message = line + "\n" + header + "\n" + line + "\n" + footer + "\n" + line
# print(message)

# id = input("아이디: ")
# password = input("비밀번호: ")
# message = "당신의 아이디는 \"" + f'{id}'+"\"이며," +" "+ "비밀번호는 \"" + f"{password}" + "\"입니다."
# print(message)

# str1= "파이썬 문자열을 골라보자"
# print(str1[0])
# print(str1[4])
# print(str1[9])
# print(str1[2])
# print(str1[6])
# print(str1[12])

# str2 = "이샘코딩학원"
# print(str2[1:3])
# print(str2[2:])
# print(str2[:2])
# print(str2[::2])
# print(str2[0::-2])

# word = "문자열과 인덱스"
# print(word[0])
# print(word[3])
# print(word[5])
# print(word[-1])

# snack = "떡볶이 순대 튀김"
# setmenu = snack[0] + snack[4] + snack[7]
# print(setmenu)

# word = "부분만 바꾸려고 하면 에러가 나요"
# print(word)
# # word[0] = '수'
# word = "새로 만들어 덮어쓰기는 가능"
# print(word)

# word = "슬라이싱으로 다양하게 문자를 잘라봅시다"
# print(word[0:4])
# print(word[7:9])
# print(word[5:])
# print(word[:12])
# print(word[::3])
# print(word[::-3])

# song = "록도닳 고르마 이산두백 과물해동"
# reverse = song[::-1]
# print(reverse)

# song="동해물과 백두산이 마르고 닳도록"
# part_song = song[:4]
# print(part_song)
# part_song = song[5:13]
# print(part_song)
# part_song=song[14:]
# print(part_song)

# word = input("문자열을 입력하세요 : ")
# print(word[1::2])

# word = input("주민번호를 입력하세요(-포함): ")
# print(word[2:6])

# word = "타파에벅서이썬스나짱만스"
# answer= word[11] + word[0] + word[3] + word[7] + word[2] + word[4] +word[10] +word[8]
# print(answer)

song = """동해물과 백두산이 마르고 
닳도록

하느님이 보우하사 
우리나라 만세.

무궁화 삼천리 화려강산

대한 사람, 대한으로 
길이 보전하세"""
print(song[36:38])
