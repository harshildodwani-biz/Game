


lane=[[] for _ in range(5)]

# ek index[0] tower index[1] goblin
#eg lane [[1,0],[1,1]]
def addTower(towIndex):
    global lane
    lane[towIndex].insert(0,1)
    print(lane)

def addEnemy():
    global lane
    if(lane[0][0]==1):
        lane[0][0]=lane[0][0]+1
    lane[0].insert(1,1)
    print(lane)



while(True):

    print("1. Add Tower\n2.Spawn Enemy\n3.Run Game\n4.Status\n5.History\n6.Quit")

    cmdd=int(input("Enter your command: "))

    match cmdd:

        case 1:
            towIndex=int(input("Enter tower index: "))
            addTower(towIndex)
        case 2:
            addEnemy()
        case _:
            print("Invalid command")

