# 문제1) Person 클래스
# 사람을 표현하는 Person 클래스를 만드세요.
# - 속성 : 이름, 성별, 나이, 키, 몸무게, 직업, 혈액형, 건강상태, 수면중여부
# - 객체를 만들 때 이름, 나이, 키, 수면중여부만 받고, 나머지는 나중에 값을 넣을 수 있도록
# - 사람 두 명을 만들어서 속성을 출력하세요.
# ※ 매개변수 기본값을 활용합니다.

class Person:
    def __init__(self, name, age, height, sleeping):
        self.name = name
        self.age = age
        self.height = height
        self.sleeping = sleeping

        self.gender = None
        self.weight = None
        self.job = None
        self.blood = None
        self.health = None

    def show(self):
        print(f'이름:{self.name} 나이: {self.age} 키: {self.height} 수면중여부: {self.sleeping} 성별: {self.gender} 몸무게: {self.weight} 직업:{self.job} 혈액형: {self.blood} 건강상태: {self.health}')

james = Person("제임스", 30, 177, False)
maria = Person("마리아", 22, 154, True)

james.show()
maria.show()

james.gender = "남성"
james.job = "개발자"
james.blood = "A형"
james.show()

# 문제2) Monitor 클래스
# - 속성 : 인치(inch), 제조사(company), 모델명(model)
# - 생성자에서 세 값을 모두 받아서 저장
# - print_info() : 아래 형태로 정보 출력
# 제조사:삼성 모델명:더프레임 인치:65인치
# 제조사:LG 모델명:올레드 인치:80인치

class Monitor:
    def __init__(self, inch, company, model):
        self.inch = inch
        self.company = company
        self.model = model

    def print_info(self):
        print(f'제조사:{self.company} 모델명:{self.model} 인치:{self.inch}')

samsung = Monitor(65, "삼성", "더프레임")
lg = Monitor(80, "LG", "올레드")
Monitor.print_info(samsung)
Monitor.print_info(lg)

    
# 문제3) TV 클래스
# 아래 실행 코드가 동작하도록 TV 클래스를 만드세요.
# my_tv = TV('LG', 2021, 43)
# my_tv.show()                → LG제품 2021년형 43인치 TV

class TV:
    def __init__(self, company, year, inch):
        self.company = company
        self.year = year
        self.inch = inch

    def show(self):
        print(f'{self.company}제품 {self.year}년형 {self.inch}인치 TV')

my_tv = TV('LG', 2021, 43)
my_tv.show()

# 문제4) 도형 클래스
# 아래 실행 코드가 동작하도록 Circle, Rectangle, Triangle 클래스를 만드세요.
# circle = Circle()
# circle.set_radius(5)
# print('넓이 :', circle.get_area())       # 반지름 * 반지름 * 3.14

class Circle:
    def __init__(self):
        self.radius = 0

    def set_radius(self, radius):
        self.radius = radius

    def get_area(self):
        return self.radius * self.radius * 3.14

circle = Circle()
circle.set_radius(5)
print('넓이 :', circle.get_area())

# rec = Rectangle(10, 5)
# print('넓이 :', rec.get_area())          # 밑변 * 높이

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

rec = Rectangle(10, 5)         
print('넓이 :', rec.get_area())

# tri = Triangle()
# tri.set_size(6, 8)
# print('넓이 :', tri.get_area())          # 밑변 * 높이 / 2

class Triangle:
    def __init__(self):
        self.width = 0
        self.height = 0

    def set_size(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height / 2


tri = Triangle()                  
tri.set_size(6, 8)                
print('넓이 :', tri.get_area())   