#game 내의 객체들의 생성과 소멸을 관리하는 모듈

#world[0] : layer 0
#world[1] : layer 1
world = [[], [], []]  # 게임 내의 객체들을 담는 리스트


# 게임 월드에 객체 추가
def add_object(o, depth = 0):
    world[depth].append(o)  # 객체를 리스트에 추가

# 게임 월드에 객체 리스트를 추가하는 함수
def add_objects(ol, depth = 0): # add_objects([ball1, ball2, ...], 1)
    world[depth] += ol

# 게임 월드의 모든 객체 업데이트
def update():
    for layer in world:
        for o in layer:
            o.update()

# 게임 월드의 모든 객체 그리기
def render():
    for layer in world:
        for o in layer:
            o.draw()

# 게임 월드에서 객체 삭제
def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    raise Exception("월드에 존재하지 않는 객체를 삭제하려고 시도함.")