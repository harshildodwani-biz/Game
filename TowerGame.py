

base
lane=[[0]*2 for _ in range(5)]

# ek index[0] tower index[1] goblin
#eg lane [[1,0],[1,1]]
def addTower(towIndex):
    global lane
    if(lane[towIndex][0]==0):
        lane[towIndex][0]=1
    else:
        print("Tower already full")

    print(lane)

def addEnemy():
    global lane
    lane[0][1]=lane[0][1]+1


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

        case 3:
            runGame()
        case _:
            print("Invalid command")

