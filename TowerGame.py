

baseHealth=10
turn=0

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


def attackByTower():
    global lane

    for index in range(5):
        if(lane[index][0]==1):
            if(lane[index-1][1]>0):
                lane[index-1][1]-=1
                continue
            elif(lane[index][1]>0):
                lane[index][1]-=1
                continue
            elif(lane[index+1][1]>0):
                lane[index+1][1]-=1
                continue

def moveEnemy():
    global lane

    incoming_value=0
    for index in range(5):
        backup=lane[index][1]
        lane[index][1]=incoming_value
        incoming_value=backup



def runGame():
    global turn
    global lane
    print("Before Run lane =", lane)
    attackByTower()
    moveEnemy()
    print("Current turn =",turn)
    turn+=1
    print("After Run lane =",lane)

def status():
    global lane
    print(lane)
    print("Current turn =",turn)
    print("Health =",baseHealth)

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

        case 4:
            status()
        case _:
            print("Invalid command")

