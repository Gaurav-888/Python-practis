from plyer import notification 
import time  #Delay

if __name__ == "__main__" :
    while True :
        notification.notify(
            title = "*** Take Rest ***", 
            message = "You work so many time thet take rest and improv your capicity and reset mood " ,
            app_icon = "C:/Users/Gaurav/Pictures/gauravpic.jpg",
            timeout = 10)
        time.sleep(10)






