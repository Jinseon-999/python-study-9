mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']

both = []       # 이틀 모두 출석
mon_only = []   # 월요일만 출석
tue_only = []   # 화요일만 출석

for name in mon:
    if name in tue:
        both.append(name)

for name in mon:
    if name not in tue:
        mon_only.append(name)

for name in tue:
    if name not in mon:
        tue_only.append(name)

print("이틀 모두:", both)
print("월요일만:", mon_only)
print("화요일만:", tue_only)

all_students = []   # 한번이라도 출석

for name in mon:
    if name not in all_students:
        all_students.append(name)

for name in tue:
    if name not in all_students:
        all_students.append(name)

print("출석한 학생 수:", len(all_students))