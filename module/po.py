# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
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


def next():
    t.sleep(1)
    py.press("f3")
    t.sleep(1)
    py.press("f2")
    t.sleep(1)
    py.moveTo(-914, 455)
    t.sleep(1)
    py.click(button="left")

    t.sleep(1)
    py.moveTo(-1422, 564)
    t.sleep(1)
    py.click(button="left")
    t.sleep(1)
    py.moveTo(-1849, 142)
    py.click(button="left")
    t.sleep(1)


def bot_po():
    print("BOT PO MEMULAI.....")
    t.sleep(5)
    print("BOT LAGI KERJA, JANGAN GANGGU....")

    with open("data/data.txt", "r", encoding="utf-8") as file:
        datas = file.read().splitlines()

    for data in datas:
        if not data.strip():
            continue

        item = data.split("\t")

        if item[0].strip().lower() == "next":
            print("Lanjut Ke Po Selanjutnya...\n")
            next()
            continue

        if len(item) < 2:
            print(f"Lewati baris tidak lengkap: {data}\n")
            continue

        print(f">>:{item[0]}..")
        type(item[0], delay=0)
        t.sleep(0.5)
        py.press("enter")
        t.sleep(0.5)
        type(item[1], delay=0.1)
        print("DONE")

        for i in range(9):
            py.press("enter")

    py.press("f3")
    t.sleep(1)
    py.press("f2")
    print("PROGRAM SELESAI")