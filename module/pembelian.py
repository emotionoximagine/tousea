import pyautogui as py
import time as t


def shorcut(command1, command2):
    py.keyDown(command1)
    py.keyDown(command2)

    py.keyUp(command1)
    py.keyUp(command2)


def type(message: str, delay=0.2, enter=True):
    py.write(message, interval=delay)
    t.sleep(1)

    if enter:
        py.press("enter")

def bot_beli():   
    print("BOT PO MEMULAI.....")
    t.sleep(5)
    print("BOT LAGI KERJA, JANGAN GANGGU....")
    
    
    with open("data/tj.txt", "r") as file:
        datas = file.read().split("\n")
    
    
    for data in datas:
        item = data.split("\t")

        print(f"lagi kerja:{item[0]}..\n")
        type(item[0], delay=0, enter=False)
        py.press("enter")
        t.sleep(1)
        type(item[1], delay=0.1)
    
        for i in range(7):
            py.press("enter")
            t.sleep(0.1) 
        type(item[2], delay=0.1)      
    
    py.press("f3")
    
    t.sleep(1)
    
    py.press("f2")
    print("PROGRAM SELESAI")
    