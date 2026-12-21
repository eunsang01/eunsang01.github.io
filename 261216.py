# num1=17
# print(num1)
# print("10진수 17={0}".format(num1))
# print("10진수 17의 8진수={0:o}".format(num1))
# print("10진수 17의 16진수={0:x}".format(num1))

# num2=98
# print("{0} {1:c}".format(num2,num2))

# float1=1234.567
# print(float1)
# print("기본 출력 {0:f}".format(float1))
# print("지수표기법 {0:e}".format(float1))
# print("소수 둘쨰자리까지 {0:.2f}".format(float1))

# txt1="Hello"
# txt2="World!"
# print("기본 출력\n{0:s} {1:s}".format(txt1,txt2))
# print("7칸 출력\n{0:7s} {1:7s}?".format(txt1,txt2))

# num1=17
# print(num1)
# print(f'10진수 17={num1}')
# print(f'10진수 17의 8진수={num1:o}')
# print(f'10진수 17의 16진수={num1:x}')

# num2=100
# print(f"{num2} {num2:c}")

# float1=1234.567
# print(float1)
# print(f"기본 출력 {float1:f}")
# print(f"지수표기법 {float1:e}")
# print(f"소수 둘째자리까지 {float1:.2f}")

# txt1="Hello"
# txt2="World!"
# print(f'기본 출력\n{txt1:s} {txt2:s}')
# print(f'7칸 출력\n{txt1:7s} {txt2:7s}?')

# r=5
# pi=3.14
# print('넓이는 %d * %d * %.2f=%.1f'%(r,r,pi,r*r*pi))

# r=5
# pi=3.14
# print('넓이는 {0} * {1} * {2:.2f} = {3:.1f}'.format(r,r,pi,r*r*pi))

# r=5
# pi=3.14
# print(f'넓이는 {r:d} * {r:d} *{pi:.2f} = {r*r*pi:.1f}')

# golden_ratio=1.61804
# print(f'소수 첫째 자리까지 출력 : {golden_ratio:.1f}')
# print(f'소수 둘째 자리까지 출력 : {golden_ratio:.2f}')
# print(f'소수 셋째 자리까지 출력 : {golden_ratio:.3f}')
# print(f'소수 넷째 자리까지 출력 : {golden_ratio:.4f}')

# input1 = input('입력>>')

# print(input1, int(input1)+int(input1))
# print(type(input1), type(int(input1)))

# passwd = input("비밀번호 : ")
# print(input("id : "), "입력")

# passwd = input("비밀번호 : ")
# print(type(passwd))

# print(int("30000"),int(50.0),int(True))

# print(float("3.14"),float(5),float(False))

# print(str(5),str(1.23),str(True))

# egg = input("계란은 몇 개?")
# print(egg,"가 두배가 되면? " , egg+egg, type(egg))
# egg = int(egg)
# print(egg,"가 두배가 되면? ", egg+egg, type(egg))

# attack = input("공격력은?")
# scale = input("배율은?")
# print("데미지는 ", attack*scale)

# attack = int(input("공격력은?"))
# scale = float(input("배율은?"))
# print("데미지는 ", attack*scale)

# minute = input("분을 입력하세요 :")
# minute = int(minute)
# second = 60*minute
# text = str(minute)+"분="+str(second)+"초"
# print(text)

# nickname = input("닉네임을 입력하세요 : ")
# print("환영합니다", nickname+'님!')

# float1 = float(input("실수를 입력하세요 : "))
# num1 = int(10)
# print(f'{float1*num1:.3f}')

# num1=int(input("첫번쨰 숫자를 입력하세요 :"))
# num2=int(input("두번째 숫자를 입력하세요 :"))
# num3=int(input("세번쨰 숫자를 입력하세요 :"))
# print("총합은", num1+num2+num3)

r=int(input("반지름을 입력하세요 : "))
pi=3.14
print("원의 넓이는", r*r*pi)
print("원의 둘레길이는", r*2*pi)
