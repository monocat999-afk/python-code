def calc_activity(step):
    won = False
    if step >= 10000:
        print("you pass goal!!")
        print("OMG you winner!!")
        won = True

    return step * 0.4, won


def badge(step):
    if step >= 1000:
        print("receive badge : Marathoner")
    elif step >= 500:
        print("receive badge : Sprinter")
    else:
        print("receive badge : Walker")


while True:
    step = int(input("enter your step: "))
    cal, won = calc_activity(step)
    print("you walk", step, "step")
    print("you lose", cal, "cal")
    badge(step)

    if won:
        break

    choice = input("exit/break?(Enter y/n): ").strip().lower()
    if choice == "y":
        print("see you next time")
        break
    elif choice == "n":
        print("wow! keep going")
    else:
        print("error")
