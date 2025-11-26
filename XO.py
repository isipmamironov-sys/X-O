import os
import random

def printPlace(place, size):
    y = 1
    print("Это ваше игровое поле\n   ", end = '')
    for i in range(1, size + 1):
        print(i, " ", end = '')
    print()

    for i in place:
        print(y, " ", end = '')
        y += 1
        for j in i:
            print(j, " ", end = '')
        print()

def clear():
    os.system('cls')

def check_winner(place, x, y, znak, size):
    global isPlaying
    count = 0
    for i in range(size):
        if (place[x][i] == znak):
            count += 1
        else:
            count = 0
        if (count == 3):
            isPlaying = False
            return True
    count = 0
    for i in range(size):
        if (place[i][y] == znak):
            count += 1
        else:
            count = 0
        if (count == 3):
            isPlaying = False
            return True
    
    if (x == y):
        count = 0
        for i in range(size):
            if (place[i][i] == znak):
                count += 1
            else:
                count = 0
            if (count == 3):
                isPlaying = False
                return True
            
    if (x + y == size - 1):
        count = 0
        for i in range(size):
            if (place[i][size-1-i] == znak):
                count += 1
            else:
                count = 0
            if (count == 3):
                isPlaying = False
                return True
    return False

def game1v1(turn, znak, place, xWin, oWin):
    y = int(turn[0]) - 1
    x = int(turn[1]) - 1
    if (place[x][y] == '.'):
        place[x][y] = znak
    else:
        clear()
        print("По координатам:", turn, "уже стоит:", place[x][y], "\nВыберете другие координаты")
        return place, znak, xWin, oWin

    clear()
    

    if (check_winner(place = place, x = x, y = y, znak = znak, size = size)):
        print(znak, "победил!")
        if(znak == "X"):
            xWin += 1
        elif(znak == "O"):
            oWin += 1
        place = [['.' for i in range(size)] for i in range(size)]

    elif (all(place[i][j] != '.' for i in range(size) for j in range(size))):
            print("Ничья!")
            isPlaying = False
            place = [['.' for i in range(size)] for i in range(size)]
    
    if(znak == 'X'):
        return place, 'O', xWin, oWin
    else:
        return place, 'X', xWin, oWin

def gameVsBot(znak, place, size, xWin, oWin):

    x = random.randint(0, size - 1)
    y = random.randint(0, size - 1)

    if (place[x][y] == '.'):
        place[x][y] = znak
    else:
        place, znak, xWin, oWin = gameVsBot(znak = znak, place = place, size = size, xWin = xWin, oWin = oWin)

    clear()
    if (check_winner(place = place, x = x, y = y, znak = znak, size = size)):
        print(znak, "победил!")
        if(znak == "X"):
            xWin += 1
        elif(znak == "O"):
            oWin += 1
        place = [['.' for i in range(size)] for i in range(size)]

    elif (all(place[i][j] != '.' for i in range(size) for j in range(size))):
            print("Ничья!")
            isPlaying = False
            place = [['.' for i in range(size)] for i in range(size)]

    print("Ход О\n   ", end = '')
    return place, 'X', xWin, oWin

with open("Stat.txt", "r", encoding="utf-8") as file:
    xWin = int(file.readline())
    oWin = int(file.readline())

print("Добропожаловать в крестики-нолики!\n")

while (True):
    try:
        size = int(input("Введите размеры игрового поля (3-9): "))
        if (size in range(3, 10)):
            break
    except:
        input("Введено не верное значение. Для продолжения нажмите Enter")
        clear()
clear()

place = [['.' for i in range(size)] for i in range(size)]

x = size
y = 1

printPlace(place = place, size = size)


while (True):
    with open("Stat.txt", "r", encoding="utf-8") as file:
        xWin = int(file.readline())
        oWin = int(file.readline())
    isPlaying = True

    while (True):
        try:
            userInput = int(input("Введите режим игры, указав только его номер:\n1. Игра против робота\n2. Игра против друга\n3. Показать статистику\n\n"))
            if (userInput in range(1, 4)):
                clear()
                break
        except:
            input("Введено не верное значение. Для продолжения нажмите Enter")
            clear()

    if(userInput == 1):
        if(random.randint(1, 2) == 1):
            print("Вы игрaете за Х и начинаете первым")
            znak = 'X'
        else:
            print("О ходят первыми")
            znak = 'O'
        
        while (isPlaying):
            printPlace(place = place, size = size)
            if(znak == "X"):
                try:
                    userInput = input("Ход Х, введите номер ячейки: ")
                    if (userInput != ""):
                        if(int(userInput) in range(11, 100)):
                            place, znak, xWin, oWin = game1v1(turn = userInput, znak = znak, place = place, xWin = xWin, oWin = oWin)
                        else:
                            input("Введено не верное значение. Для продолжения нажмите Enter")
                            clear()
                        clear() 
                    else:
                        input("Введено не верное значение. Для продолжения нажмите Enter")
                        clear() 
                except:
                    input("Введено не верное значение. Для продолжения нажмите Enter")
                    clear()
            else:
                place, znak, xWin, oWin = gameVsBot(znak = znak, place = place, size = size, xWin = xWin, oWin = oWin)

    elif (userInput == 2):
        printPlace(place = place, size = size)
        znak = 'X'
        while (isPlaying):
            try:
                userInput = input(f"Ход {znak}, введите номер ячейки: ")
                try:
                    if(int(userInput) in range(11, 100)):
                        place, znak, xWin, oWin = game1v1(turn = userInput, znak = znak, place = place, xWin = xWin, oWin = oWin, size = size)
                    else:
                        input("Введено не верное значение. Для продолжения нажмите Enter")
                        clear()
                except:
                   input("Введено не верное значение. Для продолжения нажмите Enter")
                   clear() 
            except:
                input("Введено не верное значение. Для продолжения нажмите Enter")
                clear()
            printPlace(place = place, size = size)
    
    elif (userInput == 3):
        print(f"Победы Х = {xWin}\nПобеды О = {oWin}\n\n")
    
    with open("Stat.txt", "a", encoding="utf-8") as file:
        file.truncate(0)
        file.write(str(xWin))
        file.write("\n")
        file.write(str(oWin))