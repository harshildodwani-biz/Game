class Game:
    baseHealth = 10
    turn = 0

    lane = [[0] * 2 for _ in range(6)]




    @staticmethod
    def runGame():
        print("Before Run lane =", Game.lane)
        Tower.attackByTower()
        Enemy.moveEnemy()
        # Game.checkBaseHealth()
        print("Current turn =", Game.turn)
        Game.turn += 1
        print("After Run lane =", Game.lane)

    @staticmethod
    def status():
        print("RUNNING")
        print("TURN",Game.turn)
        print("HEALTH",Game.baseHealth)

        print("LANE",Game.lane)


class Tower:
    t_count=1
    towers=[]

    @staticmethod
    def addTower(towIndex):

        if (Game.lane[towIndex][0] == 0):
            t_id = "T" + str(Tower.t_count)
            Tower.towers.append(t_id)
            Game.lane[towIndex][0] = 1
            # print(Added T1 tower on lane1 at position 2.)
            print("Added",t_id,"tower on lane1 at position",towIndex)
            Tower.t_count+=1
        else:
            print("Tower already full")

        print(Game.lane)

    @staticmethod
    def attackByTower():

        for index in range(5):
            if (Game.lane[index][0] == 1):
                if (index<=3 and Game.lane[index + 1][1] > 0):
                    Game.lane[index + 1][1] -= 1
                    continue
                elif (Game.lane[index][1] > 0):
                    Game.lane[index][1] -= 1
                    continue
                elif (Game.lane[index - 1][1] > 0):
                    Game.lane[index - 1][1] -= 1
                    continue


class Enemy:
    e_count = 1
    enemies = []

    @staticmethod
    def addEnemy():
        e_id = "E" + str(Enemy.e_count)
        Enemy.enemies.append(e_id)
        Game.lane[0][1]= Game.lane[0][1] + (1*3)

        print("Spawned",e_id,"goblin on lane1 at position 0")
        print(Game.lane)
        Enemy.e_count+=1

    @staticmethod
    def moveEnemy():

        incoming_value = 0
        for index in range(5):
            backup = Game.lane[index][1]
            Game.lane[index][1] = incoming_value
            incoming_value = backup
        Game.baseHealth=Game.baseHealth - Game.lane[index][1]




def main():
    while (True):

        # print("1. Add Tower\n2.Spawn Enemy\n3.Run Game\n4.Status\n5.History\n6.Quit")

        cmdd = input("Enter your command: ")

        match cmdd:


            # case text if text.startswith("ADD_TOWER lane1") :
            case text if text.startswith("a"):
                towIndex = cmdd[-1]
                Tower.addTower(int(towIndex))

            # case "SPAWN lane1 goblin":
            case "s":
                Enemy.addEnemy()

            # case "RUN_TURN":
            case "r":
                Game.runGame()

            case "status":
                Game.status()
            case _:
                print("Invalid command")


if __name__ == '__main__':
    main()