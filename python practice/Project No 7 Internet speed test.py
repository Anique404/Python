from tkinter import *
import speedtest

def speedcheck():
    sp=speedtest.Speedtest()
    sp.get_servers()
    down=str(round(sp.download()/(10**6),3))+(" Mbps")
    up = str(round(sp.upload()/ (10 ** 6),3)) + (" Mbps")
    labeldown.config(text=down)
    labelup.config(text=up)

st=Tk()
st.title("Internet Speed Test")
st.geometry("500x600")
st.config(bg="blue")

label=Label(st,text="Internet speed Test" , font=("Time New Roman",20,"bold"),fg="white",bg="black")
label.place(x=90,y=60,height=50,width=300)

label=Label(st,text="Download speed " , font=("Time New Roman",20,"bold"))
label.place(x=90,y=130,height=50,width=300)

labeldown=Label(st,text=" 00 " , font=("Time New Roman",20,"bold"))
labeldown.place(x=90,y=200,height=50,width=300)

label=Label(st,text="upload speed " , font=("Time New Roman",20,"bold"))
label.place(x=90,y=330,height=50,width=300)

labelup=Label(st,text=" 00 " , font=("Time New Roman",20,"bold"))
labelup.place(x=90,y=400,height=50,width=300)

button=Button(st,text="Check Speed" , font=("Time New Roman",20,"bold"),cursor="plus",
              relief="raised",bg="red",command=speedcheck)
button.place(x=90,y=530,height=50,width=300)

st.mainloop()