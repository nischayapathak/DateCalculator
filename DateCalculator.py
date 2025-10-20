def main():
    print("\nNAMASTE")
    while True:
        print("="*100+"\n\n")
        print("\nTo USE program PRESS any key\nTo EXIT PRESS 0")
        a = input("enter choice: ")
        if a.strip() == "0":
            print("\nTHANK YOU\n=========")
            break
        else:
            print(ans())


def ans():
    a = datecalc()
    print("="*100+"\n\n")
    
    # x wali date
    dx = a[6]%7
    if dx == 1:
        print("Monday    ",end = " ")
    elif dx == 2:
        print("Tueday    ",end = " ")
    elif dx == 3:
        print("Wednesday ",end = " ")
    elif dx == 4:
        print("Thursday  ",end = " ")
    elif dx == 5:
        print("Friday    ",end = " ")
    elif dx == 6:
        print("Satday    ",end = " ")
    elif dx == 0:
        print("Sunday    ",end = " ")

    w = 4 - len(str(a[4][2]))
    o = 2 - len(str(a[4][1]))
    c = 2 - len(str(a[4][0]))
    print(("0"*c)+ str(a[4][0]),("0"*o)+str(a[4][1]),("0"*w)+str(a[4][2]), sep = ".")

    # y wali date
    dx = a[7]%7
    if dx == 1:
        print("Monday    ",end = " ")
    elif dx == 2:
        print("Tueday    ",end = " ")
    elif dx == 3:
        print("Wednesday ",end = " ")
    elif dx == 4:
        print("Thursday  ",end = " ")
    elif dx == 5:
        print("Friday    ",end = " ")
    elif dx == 6:
        print("Satday    ",end = " ")
    elif dx == 0:
        print("Sunday    ",end = " ")

    w = 4 - len(str(a[5][2]))
    o = 2 - len(str(a[5][1]))
    c = 2 - len(str(a[5][0]))
    print(("0"*c)+ str(a[5][0]),("0"*o)+str(a[5][1]),("0"*w)+str(a[5][2]), sep = ".")
    
    print()
    w = a[0]//7
    e = a[0]%7

    if a[0] == 0:
        return f"\nSame Dates"
    
    elif w == 0:
        return f"\nDate Difference --> {a[0]} Days"

    elif e == 0:
        if a[1] == 0:
            if a[2] == 0:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[3]} Days\n~ {w} Weeks"
            elif a[3] == 0:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[2]} Months\n~ {w} Weeks"
            else:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[2]} Months and {a[3]} Days\n~ {w} Weeks"
        elif a[2] == 0 and a[3] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years\n~ {w} Weeks"
        elif a[3] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years and {a[2]} Months\n~ {w} Weeks"
        elif a[2] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years and {a[3]} Days\n~ {w} Weeks"
        else:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years, {a[2]} Months and {a[3]} Days\n~ {w} Weeks"

    else:
        if a[1] == 0:
            if a[2] == 0:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[3]} Days\n{e} Days\n~ {w} Weeks, {e} Days"
            elif a[3] == 0:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[2]} Months\n~ {w} Weeks, {e} Days"
            else:
                return f"\nDate Difference --> {a[0]}\n\n~ {a[2]} Months and {a[3]} Days\n~ {w} Weeks, {e} Days"
        elif a[2] == 0 and a[3] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years\n~ {w} Weeks, {e} Days"
        elif a[3] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years and {a[2]} Months\n~ {w} Weeks, {e} Days"
        elif a[2] == 0:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years and {a[3]} Days\n~ {w} Weeks, {e} Days"
        else:
            return f"\nDate Difference --> {a[0]}\n\n~ {a[1]} Years, {a[2]} Months and {a[3]} Days\n~ {w} Weeks, {e} Days"



def datecalc():
    xd,xm,xy = get_date()
    yd,ym,yy = get_date()

    x = 0
    x += yearday(xy)
    y = 0
    y += yearday(yy)

    x += monthday(xm)
    y += monthday(ym)

    x += xd
    y += yd

    if xm > 2 and leap(xy):
        x += 1
    if ym > 2 and leap(yy):
        y += 1

    d = abs(x-y)

    r = [d]
    if x >= y:
        r += datenote(xy,xm,xd,yy,ym,yd)
    else:
        r += datenote(yy,ym,yd,xy,xm,xd)
    

    r += [[xd,xm,xy]]
    r += [[yd,ym,yy]]
    r += [x]
    r += [y]

    return r
    

def get_date():
    print("\nEnter Date")
    year = 0
    while True:
        z = False
        y = input("enter year: ")
        for i in y:
            if i in "0123456789":
                z += 1 
        if z==len(y) and int(y) != 0 and int(y) < 10000:
            year = int(y)
            break
        if z == len(y) and int(y) >= 10000:
            print("Year must be less than 10000")
        print("Incorrect year\n")

    month = 0
    while True:
        m = input("enter month: ")
        m = leadzero(m)
        if m in ['1','2','3','4','5','6','7','8','9','10','11','12']:
            month = int(m)
            break
        print("incorrect month")
    
    day = 0
    if leap(year) and month == 2:
        while True:
            z = False
            d = input("enter day: ")
            d = leadzero(d)
            for i in range(1,30):
                if d == str(i):
                    day = i
                    z = True
                    break
            if z:
                break
            print("incorrect day")

    elif month == 2:
        while True:
            z = False
            d = input("enter day: ")
            d = leadzero(d)
            for i in range(1,29):
                if d == str(i):
                    day = i
                    z = True
                    break
            if z:
                break
            print("incorrect day")


    elif month in [4,6,9,11]:
        while True:
            z = False
            d = input("enter day: ")
            d = leadzero(d)
            for i in range(1,31):
                if d == str(i):
                    day = i
                    z = True
                    break
            if z:
                break
            print("incorrect day")

    else:
        while True:
            z = False
            d = input("enter day: ")
            d = leadzero(d)
            for i in range(1,32):
                if d == str(i):
                    day = i
                    z = True
                    break
            if z:
                break
            print("incorrect day")
    
    return day, month, year


def yearday(xy):
    xl = 0
    for i in range(1,xy):
        if i%100 == 0:
            if i%400 == 0:
                xl += 1
        
        elif i%4 == 0:
            xl += 1

    return 365*(xy -1) +xl


def monthday(xm):
    r = 0
    arr = [31,28,31,30,31,30,31,31,30,31,30]
    for i in range(xm -1):
        r += arr[i]

    return r
    

def leap(x):
    if x%100 == 0:
        if x%400 == 0:
            return True
    elif x%4 == 0:
        return True
    return False


def leadzero(s):
    r = ""
    z = False
    for i in s:
        if i != "0":
            z =True
        if z:
            r += i

    return r 


def datenote(xy,xm,xd,yy,ym,yd):
    w = []
    if xy > yy:
        
        if xm > ym:
            
            if xd >= yd:
                w = [xy-yy, xm-ym, xd -yd]
            
            else:
                if xm-1 in [0,1,3,5,7,8,10,12]:
                    w = [xy-yy, xm-ym -1, 31-yd +xd]
                elif xm-1 in [4,6,9,11]:
                    w = [xy-yy, xm-ym -1, 30-yd +xd]
                elif leap(xy):
                    w = [xy-yy, xm-ym -1, 29-yd +xd]
                else:
                    w = [xy-yy, xm-ym -1, 28-yd +xd]
        

        elif xm == ym:
            
            if xd >= yd:
                w = [xy-yy, xm-ym, xd -yd]    
            elif xm-1 in [0,1,3,5,7,8,10,12]:
                w = [xy-yy -1, 11- (xm-ym), 31+ xd -yd]
            elif xm-1 in [4,6,9,11]:
                w = [xy-yy -1, 11- (xm-ym), 30 +xd -yd]
            elif leap(yy):
                w = [xy-yy -1, 11- (xm-ym), 29+ xd -yd]
            else:
                w = [xy-yy -1, 11- (xm-ym), 28+ xd -yd]
                

        else:
            
            if xd >= yd:
                w = [xy-yy-1, 12- (ym-xm), xd-yd]
            elif xm-1 in [0,1,3,5,7,8,10,12]:
                w = [xy-yy-1, 11 - (ym-xm), 31- yd + xd]
            elif xm-1 in [4,6,9,11]:
                w = [xy-yy-1, 11 - (ym-xm), 30- yd + xd]
            elif leap(yy):
                w = [xy-yy-1, 11 - (ym-xm), 29- yd + xd]
            else:
                w = [xy-yy-1, 11 - (ym-xm), 28- yd + xd]
            
                
    
    elif xy == yy:
        
        if xm > ym:
            
            if xd >= yd:
                w = [0, xm-ym, xd -yd]
            else:
                if xm-1 in [0,1,3,5,7,8,10,12]:
                    w = [0, xm-ym -1, 31-yd +xd]
                elif xm-1 in [4,6,9,11]:
                    w = [0, xm-ym -1, 30-yd +xd]
                elif leap(xy):
                    w = [0, xm-ym -1, 29-yd +xd]
                else:
                    w = [0, xm-ym -1, 28-yd +xd]
        

        elif xm == ym:
            
            if xd >= yd:
                w = [0, xm-ym, xd -yd]
            else:
                if ym in [1,3,5,7,8,10,12]:
                    w = [0, 11- (xm-ym), yd -xd]
                elif ym in [4,6,9,11]:
                    w = [0, 11- (xm-ym), yd -xd]
                elif leap(yy):
                    w = [0, 11- (xm-ym), yd -xd]
                else:
                    w = [0, 11- (xm-ym), yd -xd]

        else:
            if yd >= xd:
                w = [0, ym-xm, yd-xd]
            else:
                if ym-1 in [0,1,3,5,7,8,10,12]:
                    w = [0, ym-xm -1, 31-xd +yd]
                elif ym-1 in [4,6,9,11]:
                    w = [0, ym-xm -1, 30-xd +yd]
                elif leap(xy):
                    w = [0, ym-xm -1, 29-xd +yd]
                else:
                    w = [0, ym-xm -1, 28-xd +yd]


    return w
                


if __name__ == "__main__":
    main()

