from datetime import datetime

class Student:
    def __init__(self, name, school_num, age, birthday, mbti, favorite):
        self.name = name
        self.school_num = school_num
        self.age = age
        self.birthday = birthday
        self.mbti = mbti
        self.favorite = favorite
    def introduce(self):
        print(f'이놈의 인기란. 하는 수 없지, 내 이름은 {self.name}. 학번은 {self.school_num}이고,'
              f'현재 연세는 {self.age}되시겠다. 생일은.. {self.birthday}로 알아둬. 뭐 mbti는 {self.mbti}고'
              f'다 때려치고 세상에서 가족 다음으로 오피셜히게단디즘의 {self.favorite}가 제일 좋아')
    def noSchoolpls(self):
        today = datetime.now()
        day = today.weekday()

        if day >= 5:
            print('하 하 하 하 하 학교를 안갔어')
        else:
            print('오~늘은 주중이라 등교할수 있다고해..서! 다녀왔어요!')

class Jikgye(Student):
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def getFriendly(self):
        print(f'{self.name}선배님 어색한건 싫으니까 좀 더 친해져요~')

result = Student("이규빈", 20513, 18, 'September 17th', 'ENFP', '후지와라 사토시')
result.introduce()
result.noSchoolpls()

Hiwon = Jikgye('최희원', 18)
Hiwon.getFriendly()

