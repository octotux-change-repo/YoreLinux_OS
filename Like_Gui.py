import curses
import os
Event=[]
all_file=[]
Digit=0
current_file=''
def loop_add_Digit(List):
    global Digit, current_file
    for i in list(dict.fromkeys(List)):
        if i[0]['Opertion'] == 'UP':
            Digit-=1
            if (Digit <= len(all_file)-1) and (len(all_file)-1 >= 0):
                current_file=all_file[Digit]
        elif i[0]['Opertion'] == 'DOWN':
            Digit+=1
            if (Digit <= len(all_file)-1) and (len(all_file)-1 >= 0):
                current_file=all_file[Digit]
        elif i[0]['Opertion'] == 'Enter':
            if (Digit <= len(all_file)-1) and (len(all_file)-1 >= 0):
                curses.endwin()
                current_file=all_file[Digit]
                os.system(f'cat {current_file}')
            else:
                print('the index out of range')
for root,dirs,files in os.walk('/data/data/com.termux/files/home'):
    for file in files:
        all_file.append(os.path.join(root, file))
max_position_x=(all_file.index(all_file[-1])+1)*2
def __Like_Gui__(Window):
    Window.keypad(True)
    curses.curs_set(0)
    while True:
        key=Window.getch()
        Window.clear()
        for ic in all_file:
            Window.addstr(0,(((all_file.index(ic))+1)*2),str(all_file))
        for x in range(9):
            Window.addstr(x,1,"▉")
        if key==curses.KEY_UP:
            Event.append(({'Opertion':'UP'}))
            loop_add_Digit(Event)        
            Window.addstr(0,max_position_x,f'current files:{current_file}')
        elif key==curses.KEY_DOWN:
            Event.append(({'Opertion':'DOWN'}))
            loop_add_Digit(Event)
            Window.addstr(0,max_position_x,f'current files:{current_file}')
        elif key==10:
            Event.append(({'Opertion':'Enter'}))        
            loop_add_Digit(Event)
            Window.addstr(0,max_position_x,f'current files:{current_file}')
        Window.refresh()
curses.wrapper(__Like_Gui__)
