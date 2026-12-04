# 푸드트럭 영업 프로그램을 클래스로 만드세요.


# - 푸드트럭은 여러 종류의 음식을 메뉴로 가지고 있습니다.
# - 음식(Food)은 이름, 가격, 재고를 가집니다.
#  처음에는 이름과 가격만으로 만들고, 재고는 나중에 설정할 수 있습니다.
# - 기능 : 1.메뉴보기  2.주문하기  3.재고관리  4.마감하기
#  1) 메뉴보기 : 메뉴와 함께 주문 가능한 재고까지 보여줍니다.
#  2) 주문하기 : 주문하면 가격만큼 매출이 늘고 재고가 1개 줄어듭니다. 재고가 없으면 '품절' 안내.
#  3) 재고관리 : 메뉴를 고르고 조정할 개수를 입력합니다. (음수면 감소, 0 아래로는 내려가지 않음)
#  4) 마감하기 : 남은 재고는 폐기되며, 각 음식 가격의 30%(원가)만큼 매출에서 빠집니다.
#               총매출액, 원가차감, 최종수익을 보여주고 프로그램을 종료합니다.
# - 메뉴 번호를 잘못 입력하면 다시 입력 받습니다.


# 예) 김밥 1000원, 재고 50개 중 40개 판매 → 매출 40,000원
#    남은 10개 폐기 → 원가 차감 10 x 300 = 3,000원 → 최종수익 37,000원

class FoodTruck:
    def __init__(self, name):
        self.name = name
        self.menu = []
        self.sales = 0
        
    def add_food(self, food):
        self.menu.append(food)

    def show_menu(self):
        for food in self.menu:
            print( f'''
                    음식 이름: {food.name}
                    음식 가격: {food.price}
                    음식 재고: {food.stock}
                    ''')
        
class Food:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def set_stock(self, stock):
        self.stock = stock

# 실행 코드)
# truck = FoodTruck('대박분식트럭')
# gimbap = Food('김밥', 4000)
# gimbap.set_stock(5)
# truck.add_food(gimbap)
# truck.add_food(Food('떡볶이', 6000, 5))
# truck.add_food(Food('순대', 7000, 5))
# truck.start_sales()