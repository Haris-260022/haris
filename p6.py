 
def abc():
    data=[
        [0,1,1,0,1,0],
        [1,0,1,0,1,0],
        [1,1,2,1,1,1,]
        ]
    for row in data:
        for i in row:
            if i == 2:
                print("Hit")

abc()
