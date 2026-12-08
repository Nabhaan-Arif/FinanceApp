from time import strftime
from time import sleep
from tkinter import *
from tkinter import messagebox
from tkinter import font
from tkinter import ttk
from random import *
import os
from tkinter.scrolledtext import ScrolledText

########## = = = = = = = = = = V A L U E S = = = = = = = = = = ##########
colors= ['Color (Default: White)', 'Red', 'Blue', 'Green', 'Yellow']
color_values= ['#F0F0F0', '#E86868', '#C1D0E6', '#96E882', '#EAF11E']


########## = = = = = = = = = = F U N C T I O N S = = = = = = = = = = ##########

##### Centering Top Level Window (Confirm screens) #####
def confirm_screens(width, height, title):
    x= Toplevel(window)
    x_space = (window.winfo_screenwidth() // 2) - (width // 2)
    y_space = (window.winfo_screenheight() // 2) - (height //2)
    x.geometry(f'{width}x{height}+{x_space}+{y_space}')
    x.attributes('-topmost', 1)
    x.configure(bg= 'gray')
    x.title(title)
    x.grab_set()    #to make sure that the user cant interact with the other window when the confirmation window pops up
    return x


##### Options for editing or deleting a finance / adding a note #####
def finance_opt_menu(event):
    def edit():
        edit_screen= confirm_screens(800, 600, 'Edit Finance Option')
        box= Entry(edit_screen)
        box.pack(pady=5)
        box.insert(END, option[:-4])
        def done():
            new_option= box.get()
            with open(f'Data/data01100100_01100001_01110100_01100001.txt') as f:
                files= f.readlines()
                for a in range(len(files)):
                    files[a] = eval(files[a])
                for a in files:
                    if a[0] == new_option + '.txt':
                        messagebox.showinfo('Error', 'This name already exists!')
                        return
            edit_screen.destroy()
            with open(f'Data/{option}') as f:
                data= f.readlines()
            os.remove(f'Data/{option}')
            with open(f'Data/{new_option}.txt', 'w') as f:
                f.writelines(data)
            for a in files:
                if a[0]==option:
                    ind= files.index(a)
                    files[ind] = [new_option + '.txt', a[1]]
                    break
            with open(f'Data/data01100100_01100001_01110100_01100001.txt', 'w') as f:
                for a in files:
                    f.write(str(a) + '\n')
            screen2.destroy()
            page1()
        done_button= Button(edit_screen, text= 'Done', command= done)
        done_button.pack(pady=10)
        
    def delete():
        c= messagebox.askyesno('Confirm', f'Are you sure you want to delete  "{option[:-4]}" ?')
        if c==True:
            os.remove(f'Data/{option}')
            with open('Data/data01100100_01100001_01110100_01100001.txt') as f:
                file= f.readlines()
                for a in range(len(file)):
                    file[a] = eval(file[a])
            for a in file:
                if a[0] == option:
                    file.remove(a)
            with open('Data/data01100100_01100001_01110100_01100001.txt', 'w') as f:
                for a in file:
                    f.write(str(a) + '\n')
            messagebox.showinfo('Success!', f'{option} was successfully deleted!')
            screen2.destroy()
            page1()
            
    def add_note():
        screen2.destroy()
        page3()
        
    finance_menu= Menu(screen2, tearoff=0)
    finance_menu.add_command(label= 'Edit Finance', command= edit)
    finance_menu.add_command(label= 'Delete Finance', command= delete)
    finance_menu.add_command(label= 'Add Notes', command= add_note)

    finance_menu.post(event.x_root, event.y_root)


##### Add Finance #####
def add_finance():
    add_screen = confirm_screens(1020, 400, 'Adding a new finance option')

    def add_new():
        file= name.get() + '.txt'
        with open(r'Data/data01100100_01100001_01110100_01100001.txt') as f:
            data= f.readlines()
            for a in range(len(data)):
                data[a]= eval(data[a])
        for a in data:
            if a[0]==file:
                error_msg.config(text= 'Sorry, that name already exists.')
                return
            elif file=='data01100100_01100001_01110100_01100001.txt' or file=='new_user0000000000000000000000000.txt':
                error_msg.config(text= 'Sorry, that name cannot be used.')
                return
            else:
                continue
        with open(r'Data/data01100100_01100001_01110100_01100001.txt', 'w') as f:
            data.append([file, 'You may enter your notes here!'])
            for a in data:
                f.write(str(a) +'\n')
        with open(r'Data/' + file, 'w') as f:
            date= strftime('%d %B, %Y')
            text1= 'You may enter your number along with a plus sign in the amount box below to make it a positive number'
            text2="if you want to enter a negative number to mark your expenditure, just type the number and it'll show up as a negative number (you may \
delete these)"
            f.write(f'''['{date}', '{text1}', '+10', '000000', '#F0F0F0']\n['{date}', "{text2}", '-10', '000001', '#F0F0F0']\n''')
        add_screen.destroy()
        screen1.destroy()
        page1()
    name= Entry(add_screen, font= 'helvetica 18')
    name.pack(pady=10)
    enter= Button(add_screen, text= 'Enter', font= 'calibri 15', command=add_new)
    enter.pack()

    error_msg= Label(add_screen, text= '', font= 'calibri 13',  fg= 'red', bg='gray')
    error_msg.pack(pady=20)    
    
##### Add, remove and edit buttons #####
def add_():
    date= strftime('%d %B, %Y')
    desc= entry1.get()
    amt= entry2.get()
    with open('Data/' + option) as f:
        data=f.readlines()
        for a in range(len(data)):
            data[a] = eval(data[a])
    while True:
        id_ = randint(100000, 999999)
        for i in data:
            if int(i[3])== id_:
                break
        else:
            break

        
    desc_length = font.Font(font='calibri 13').measure(desc)    #checking for length of desc
    if desc_length>2500:
        messagebox.showwarning('Error', 'Description is too long')
        return
        
    try:                                                                                                 #checking if amount is an integer and removing spaces
        temp= int(amt)
        amt= amt.replace(' ', '')
        if amt.startswith('+'):
            pass
        elif amt.startswith('-'):
            pass
        else:
            amt= '-' + amt
    except:
        messagebox.showwarning('Error', 'Please enter a valid amount')
        return

    L= [date, desc, str(amt), str(id_), select_color]
    with open('Data/' + option, 'a') as f:
        f.write(str(L) + '\n')
    str1.set('')              #empties the desc and amount entry boxes and sets dropdownbox to default
    str2.set('')
    dropdownbox.current(0)
    screen2.focus_set()      #unfocuses from the entry boxes
    scroll_canvas.destroy()
    show_info(None)


##### Adding notes ######
def done_note():
    new_note= notes_box.get('1.0', END)
    with open(f'Data/data01100100_01100001_01110100_01100001.txt') as f:
        files= f.readlines()
        for a in range(len(files)):
            files[a] = eval(files[a])
    for a in files:
        if a[0]== option:
            a[1]= new_note
            global note
            note= new_note
            break
    with open(f'Data/data01100100_01100001_01110100_01100001.txt', 'w') as f:
        for a in files:
            f.write(str(a) + '\n')
            
    screen3.destroy()
    page2()

    
##### Editing options #####
def opt_edit(event, x):
    id_ = x
    with open('Data/' + option) as f:
        data= f.readlines()
    for a in range(len(data)):
        data[a]= eval(data[a])

    #Edit
    def edit():
        for a in data:
            if a[3]==id_:
                index= data.index(a)
                break
            
        edit_screen = confirm_screens(1020, 300, 'Edit Details')
        
        frame= Frame(master=edit_screen, width= 1000, height = 30, bg='gray')                                                            #heading                                        
        title1 = Label(master = frame, text= "Date", font= 'calibri 15 bold',bg='gray').place(x= 0, y=0)
        title2 = Label(master = frame, text= "Description" , font= 'calibri 15 bold', bg='gray').place(x= 400, y= 0)
        title3 = Label(master = frame, text= "Amount", font= 'calibri 15 bold', bg='gray').place(x=900, y= 0)
        frame.pack(pady=2)

        color= data[index][4]
        main_frame= Frame(master=edit_screen, width= 1000, height = 100, bg=color)                                                                                   #content
        new_date = Entry(master = main_frame, font= 'calibri 13', bg=color); new_date.place(x= 0, y=0)
        new_date.insert(0, data[index][0])
        new_desc = Text(master = main_frame, font= 'calibri 13', wrap=WORD, width=72, height=4, bg=color); new_desc.place(x= 200, y= 0)
        new_desc.insert(END,  data[index][1] )

        def max_length(event):
            global backspace
            try:
                if backspace==True:
                    pass
            except:
                backspace= False
            if font.Font(font='calibri 13').measure(new_desc.get('1.0', END)) > 2500:
                if backspace==True:
                    backspace=False
                    return None
                else:
                    return "break"
            else:
                backspace=False
                return None
        def backspace_value(event):
            backspace=True
        new_desc.bind('<BackSpace>', backspace_value)                   #to make sure that the user can still backspace after reaching 2500 pixels
        new_desc.bind('<Key>', max_length, add='+')                         #to make sure that the max length is 2500 pixels
        new_desc.bind('<Return>', lambda event: "break")             #to make sure that the user cant press enter to go to the next line
            
        new_amount = Entry(master = main_frame, font= 'calibri 13', bg=color); new_amount.place(x=900, y= 0)
        new_amount.insert(0, data[index][2])
        main_frame.pack(pady=2)

        frame= Frame(edit_screen, bg='gray', width=1000)
        color_label= Label(frame, text='Color :', font= 'calibri 10 bold', bg='gray').pack(side='left')
        color_dropdown= ttk.Combobox(frame, values= colors, state= 'readonly')
        color_dropdown.current(color_values.index(color))
        color_dropdown.pack(side='left', padx=20)

        def edited_color(event):
            global color
            color_index= colors.index( color_dropdown.get() )
            color= color_values[color_index]
            main_frame.config(bg= color)
            new_date.config(bg=color)
            new_desc.config(bg=color)
            new_amount.config(bg=color)
            
        color_dropdown.bind('<<ComboboxSelected>>', edited_color)
        frame.pack(pady=10)

        def yes():
            global color
            new_desc_value= new_desc.get('1.0', END)                                            #to remove '\n'
            new_desc_corrected=''
            for a in new_desc_value:
                if a=='\n':
                    continue
                else:
                    new_desc_corrected+=a
                    
            try:
                temp= int(new_amount.get())                                                                                     #to make sure amount is a number
            except:
                edit_screen.attributes('-topmost', False)
                temp_window= confirm_screens(1,1,'')
                temp_window.withdraw()                                  #making a temp window to prevent interaction with confirm window when error is popped up
                messagebox.showwarning('Error', 'Please enter a valid amount')
                temp_window.destroy()
                edit_screen.attributes('-topmost', True)
                return
            
            data[index] = [new_date.get(), new_desc_corrected, new_amount.get(), id_, color]
            with open('Data/' + option, 'w') as f:
                for a in data:
                    f.write(str(a) + '\n')
            edit_screen.destroy()
            scroll_canvas.destroy()
            show_info(None)
        def no():
            edit_screen.destroy()
            
        frame= Frame(edit_screen, bg='gray')
        c_label = Label(frame, text='Confirm?', font='calibri 15 bold', bg='gray').pack(side='top')
        c_button_yes = Button(frame, text= 'yes', command= yes, font= 'calibri 15 bold').pack(side='left')
        c_button_no =  Button(frame, text='no', command= no, font= 'calibri 15 bold').pack(side='right', padx=10)
        frame.pack(pady=20)
        
        edit_screen.mainloop()

    #Delete
    def delete():
        #--confirmation--
        cfrm= messagebox.askyesno('CONFIRM', 'Are you sure you want to delete this?')
        if cfrm==True:
            pass
        else:
            return
        #--------------------
        for a in data:
            if a[3]==id_:
                data.remove(a)
                break
        with open('Data/' + option, 'w') as f:
            for a in data:
                f.write(str(a) + '\n')
        scroll_canvas.destroy()
        show_info(None)
        
    #showing options
    menu= Menu(screen2, tearoff=0)
    menu.add_command(label= 'Edit', command= edit)
    menu.add_command(label='Delete', command= delete)

    menu.post(event.x_root, event.y_root)

##### Back Button #####
def back():
    if pg==2:
        screen2.destroy()
        page1()
    if pg==3:
        screen3.destroy()
        page2()



##########   = = = = = = = = = = P A G E S = = = = = = = = = =     ##########

##### PAGE 1 #####
def page1():
    pg=1
    screen1= Canvas(master=window, width= 600, height = 500, bg='#a3a375')
    screen1.pack(fill= BOTH, expand=1)

    #scrollbar
    scroll_canvas= Canvas(screen1, bg='#a3a375')
    scroll_canvas.pack(fill=BOTH, expand=1)
    scrollbar= Scrollbar(scroll_canvas, orient=VERTICAL, command=scroll_canvas.yview)
    scrollbar.pack(side='right', fill=Y)
    def update_scroll(event):
        scroll_canvas.configure(scrollregion= scroll_canvas.bbox('all'))
    scroll_canvas.configure(yscrollcommand= scrollbar.set)
    scrollbar.bind('<Configure>', update_scroll)

    def center_frame(event):
        scroll_canvas.coords(1, scroll_canvas.winfo_width()//2, 0)
    scroll_frame= Frame(scroll_canvas, bg='#a3a375')
    scroll_canvas.create_window((scroll_canvas.winfo_width()//2 ,0), window= scroll_frame, anchor='n')
    scroll_canvas.bind('<Configure>', center_frame, add='+')

    def update_mouse(event):
        if scroll_canvas.bbox('all')[3] - scroll_canvas.bbox('all')[1] > scroll_canvas.winfo_height():
            if event.delta<1:
                scroll_canvas.yview_scroll(2, 'units')
            else:
                scroll_canvas.yview_scroll(-2, 'units')
    window.bind('<MouseWheel>', update_mouse)
    
    # Adding new buttons
    plus= Button(scroll_frame, text='+', bg= 'gray', font='calibri 30 bold', width=5, command=add_finance).pack(pady=10)
    
    #All finance buttons
    with open('Data/data01100100_01100001_01110100_01100001.txt') as f:
        files= f.readlines()
        for a in range(len(files)):
            files[a]= eval(files[a])
            
    def files_button(x):
        global option
        global note
        option= x[0]
        note = x[1]
        screen1.destroy()
        page2()
        
    for a in files:
        frame= Frame(scroll_frame, bg='black')
        button= Button(frame, text= a[0][0:-4] , bg= 'black', fg='white', font= 'calibri 20', width= 60, command= lambda x=a: files_button(x)).pack(side='left')
        with open('Data/' + a[0]) as f:                                                                                                                                                                #showing current amount
            n=0
            for a in f.readlines():
                a= eval(a)
                n += int(a[2])
        label= Label(frame, text= 'Current Amount: ' + str(n), font= 'calibri 18', width=30, bg='black', fg= 'white', bd=3, relief= 'sunken').pack(side='left', padx= 10)
        frame.pack(pady=10)

    # # # # # # # # # #
    globals().update(locals())
    # # # # # # # # # #



##### PAGE 2 #####
def page2():
    pg=2
    screen2= Canvas(master=window, bg='#a3a375', highlightthickness= 0)
    screen2.pack(fill= BOTH, expand=1)
    
    frame= Frame(screen2, width=1000, height=30, bg='#a3a375', bd=2, relief= 'raised')                                       #search option
    s_label= Label(frame, text= "SEARCH", font= 'calibri 15 bold', bg='#a3a375').pack(side=LEFT)
    search= Entry(frame, font='calibri 12', width=50)
    search.pack(side= LEFT, padx=10)
    finance_opt= Button(frame, text='Options', font='helvetica 10 bold', bg='black', fg= 'white')
    finance_opt.pack(side=RIGHT, padx=20)             #options for edit/delete/notes
    finance_opt.bind('<Button-1>', finance_opt_menu)
    frame.pack(pady=5)
    
    # View Finance
    def show_info(event):
        scroll_canvas= Canvas(screen2, bg='#a3a375', highlightthickness=0)                                                                                     #adding a scroll bar
        scroll_canvas.pack(fill= BOTH, expand= 1)
        scrollbar= Scrollbar(scroll_canvas, orient=VERTICAL, command=scroll_canvas.yview)
        scrollbar.pack(side=RIGHT, fill=Y)
        def update_scroll(event):
            scroll_canvas.configure(scrollregion= scroll_canvas.bbox('all'))
        scroll_canvas.configure(yscrollcommand=scrollbar.set)
        scroll_canvas.bind('<Configure>', update_scroll)
        
        def center_frame(event):                #to center the objects in the canvas
            scroll_canvas.coords(1, scroll_canvas.winfo_width() // 2 + 1000, 0)   #the +1000 was added to line the contents properly (the frame width below is 1000)#
        scroll_frame= Frame(scroll_canvas, bg='#a3a375')
        scroll_canvas.create_window(( scroll_canvas.winfo_width() // 2 +2040 , 0), window= scroll_frame, anchor= 's') #ive no idea why the +2040 worked here... but i just tried diff numbers to manually put it in the right place#
        scroll_canvas.bind('<Configure>', center_frame, add= '+')

        def mouse_scroll(event):
            if scroll_canvas.bbox('all')[3] - scroll_canvas.bbox('all')[1] > scroll_canvas.winfo_height():   #this makes sure that you cant scroll if the height of the contents inside the canvas is less than the size of the canvas {canvas.bbox('all' returns a tuple with the location of the bounding box of all the contents in the canvas: (xmin, ymin, xmax, ymax) } #
                if event.delta<0:
                    scroll_canvas.yview_scroll(2, 'units')
                else:
                    scroll_canvas.yview_scroll(-2, 'units')
        window.bind('<MouseWheel>', mouse_scroll)

        with open('Data/' + option) as f:
            global data
            temp_data=f.readlines()
            data = []
            for a in temp_data:
                data.append(eval(a))

        amt =0
        for a in data:
            amt += int(a[2])

            if search.get().lower() in a[1].lower() or search.get().lower() in a[0].lower():
                color= a[4]
                frame= Frame(master=scroll_frame, width= 1000, height = 30, bg=color)                                                                                                  #Contents
                date = Label(master = frame, text= a[0], font= 'calibri 13', bg=color).place(x= 0, y=0)
                
                desc = Label(master = frame, text= a[1], font= 'calibri 13', wraplength=650, justify='left', bg=color); desc.place(x= 200, y= 0)
                text_width = font.Font( font = 'calibri 13' ).measure( a[1] )
                amount = Label(master = frame, text= a[2], font= 'calibri 13', bg=color).place(x=900, y= 0)
                #edit/delete finance--
                opt= Button(frame, text='⋮', font= 'calibri 13 bold', height=1, relief='groove', bg=color)
                opt.bind('<Button-1>', lambda e, x=a[3]: opt_edit(e,x))
                opt.place(x=975, y=0)
                #-------------------------

                if text_width>650 and text_width<1300:
                    frame.config(height=45)
                    opt.config(height=2)
                elif text_width>1300 and text_width<1950:
                    frame.config(height=70)
                    opt.config(height=3)
                elif text_width>1950:
                    frame.config(height=95)
                    opt.config(height=4)
                    
                frame.pack(pady=2)

        frame= Frame(master=scroll_frame, width= 1000, height = 30)                                                                                                   #current amount
        amt_label = Label(master = frame, text= "Current Amount : " + str(amt), font= 'calibri 15 bold').pack()
        frame.pack(pady=5)

        globals().update(locals())

    def update_search(event):
        scroll_canvas.destroy()
        show_info(event)
    search.bind('<KeyRelease>', update_search)
    frame.pack()
    
    frame= Frame(master=screen2, width= 1000, height = 30, bg='#a3a375')                                                                                #headings
    title1 = Label(master = frame, text= "Date", font= 'calibri 15 bold',bg='#a3a375').place(x= 0, y=0)
    title2 = Label(master = frame, text= "Description" , font= 'calibri 15 bold', bg='#a3a375').place(x= 400, y= 0)
    title3 = Label(master = frame, text= "Amount", font= 'calibri 15 bold', bg='#a3a375').place(x=900, y= 0)
    frame.pack(pady=2)

    show_info(None)
    

    # Add Finance
    frame= Frame(screen2,bg='#a3a375')
    
    desc_frame= Frame(frame, bg='#a3a375')
    label1= Label(desc_frame, text= "Description :", font= 'calibri 12 bold', bg='#a3a375').pack(side='left')
    str1= StringVar()
    entry1= Entry(desc_frame, font= 'calibri 10', width = 80, text= str1)
    entry1.pack(side='right', padx= 10)
    desc_frame.pack(side='left')

    amt_frame= Frame(frame, bg='#a3a375')
    label2= Label(amt_frame, text= "Amount :", font= 'calibri 12 bold', bg='#a3a375').pack(side='left')
    str2= StringVar()
    entry2= Entry(amt_frame, font= 'calibri 10', width = 50, text=str2)
    entry2.pack(side='right', padx= 10)
    amt_frame.pack(side='left')

    dropdownbox= ttk.Combobox(frame, values= colors, state= 'readonly')
    dropdownbox.current(0)
    dropdownbox.pack(side='left', padx=10)
    
    global select_color
    select_color= '#F0F0F0'
    def selected_color(event):
        global select_color
        select_color= dropdownbox.get()
        color_index= colors.index(select_color)
        select_color= color_values[color_index]
    dropdownbox.bind('<<ComboboxSelected>>', selected_color)
    
    add_button= Button(master=frame, text= "   Add   ", command= add_, bg='gray', font='calibri 9 bold').pack(side= 'left')
    
    frame.pack(side='bottom', pady=10)


        

    # # # # # # # # # #
    back_button= Button(screen2, text="<", height=2, width=3, command= back, bg='gray', font= 'calibri 10 bold').place(x=5, y=5)
    globals().update(locals())
    # # # # # # # # # #


##### PAGE 3 #####
def page3():
    pg= 3
    screen3= Canvas(master=window, bg='#a3a375', highlightthickness= 0)
    screen3.pack(fill= BOTH, expand=1)
    
    heading = Label(screen3, text= f'Add your notes here for "{option[:-4]}"', font= 'calibri 18', bg='#a3a375').pack(pady=5)
    notes_box= ScrolledText(screen3, wrap= WORD, font= 'calibri 14')
    notes_box.pack(expand= 1, fill= BOTH)
    notes_box.insert(END, note)

    frame= Frame(screen3, bg='#a3a375')
    cancel_button= Button(frame, text= 'Cancel', font= 'calibri 17 bold', command= back, width=40)
    cancel_button.pack(padx=10, side=LEFT)
    done_button= Button(frame, text= 'Done', font= 'calibri 17 bold', command= done_note, width= 40)
    done_button.pack(padx=10, side= RIGHT)
    frame.pack(pady=5)

    
    # # # # # # # # # #
    globals().update(locals())
    # # # # # # # # # #


##### PAGE NEW_USER #####
def page_new_user():
    full_msg= ''
    for a in lines[1:]:
        full_msg+= a
    new_user_msg= Label(window, bg='#a3a375', text= full_msg, wrap=600, font= 'helvetica 15').pack(pady=20)
    with open('Data/new_user0000000000000000000000000.txt', 'w') as f:
        lines[0] = 'new_user = False\n'
        for a in lines:
            f.write(a)

    # # # # # # # # # #
    globals().update(locals())
    # # # # # # # # # #
    


##########     = = = = = = = = = = M A I N = = = = = = = = = =     ##########
confirm= 'no'
pg=1 
while True:
    if confirm=='yes':
        break
    elif confirm=='no':
        #####  OPENING SCREEN   #####
        window= Tk()
        window.title('Finances')
        window.configure(bg='#a3a375')
        window.geometry('1200x700')
        window.state('zoomed')

        ## FOR NEW USERS ##
        with open('Data/new_user0000000000000000000000000.txt') as f:
            lines= f.readlines()
            if lines[0].startswith('new_user=') or lines[0].startswith('new_user ='):
                if 'True' in lines[0]:
                    pg=0
                    page_new_user()
                elif 'False' in lines[0]:
                    pass
       ## ## ## ## ##

        if pg==1:
            page1()
        elif pg==2:
            page2()
            
        window.mainloop()

    confirm= messagebox.askquestion("CONFIRM", "   Are you sure you want to exit the app?  ")
