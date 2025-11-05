from tkinter import *
import os         # os means operating system

def restart():
    os.system("shutdown /r /t 2")

def restart_time():
    os.system("shutdown /r /t 1")

def log_out():
    os.system("shutdown /l /t 3")

def shutdown():
    os.system("shutdown /s /t 2")

st=Tk()
st.title("Shutdown App")
st.geometry("500x500")
st.config(bg="blue")


r_button = Button(st , text="Restart" ,font=("Time New Roman","20","bold"),
                  relief="raised",cursor="plus",command=restart)
r_button.place(x=150,y=60,height=50,width=200)

rt_button = Button(st , text="Restart time" ,font=("Time New Roman","20","bold"),
                   relief="raised",cursor="plus",command=restart_time)
rt_button.place(x=150,y=160,height=50,width=200)

lg_button = Button(st , text="Log Out" ,font=("Time New Roman","20","bold")
                   ,relief="raised",cursor="plus",command=log_out)
lg_button.place(x=150,y=260,height=50,width=200)

shut_button = Button(st , text="Shutdown" ,font=("Time New Roman","20","bold"),
                     relief="raised",cursor="plus",command=shutdown)
shut_button.place(x=150,y=360,height=50,width=200)


st.mainloop()