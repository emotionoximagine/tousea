# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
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

def bot_flush():   
    print("BOT DISCONTINUE + FLUSH MEMULAI.....")
    t.sleep(5)
    print("BOT LAGI KERJA, JANGAN GANGGU....")
    
    
    with open("data/unused.txt", "r") as file:
        datas = file.read().split("\n")
    
    
    for data in datas:
        item = data.split("\t")
        type(item[0], delay=0)
    
    
    py.press("f3")
    
    t.sleep(1)
    
    py.press("f2")
    print("PROGRAM SELESAI")

    