import pywhatkit as pwk
import time
import string

class Cleaner(object):
    def __init__(self, data):
        self.data = data 
        self.cleaned_data = {}
    
    def clean(self):
        file = self.data
        lis = []
        c = 0
        try: 
            with open(file, 'r') as file:
                for line in file:
                    c += 1
                    line = line.split()
                    self.cleaned_data[line[0]] = line[1]

                    
        except Exception as e:
            print(f"There was an erro: {e}")

        print(lis, 'lis')

        print(self.cleaned_data, 'cleaned', c)

        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\first\\data.txt'
sent = "C:\\Users\\akeyd\\MyProjects\\SNI\\first\\sent_list.txt"
log = "C:\\Users\\akeyd\\MyProjects\\SNI\\first\\log.txt"

cleaner = Cleaner(file)
data = cleaner.clean()

img = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\rtm.jpg'
rtm_msg = '''Welcome to KNUST! 👋

Start your campus journey with God at The Lord’s Shepherd Ministries International.
Join us for worship, fellowship, and a life-transforming Word as you settle in and build your new family on campus. 

💒Venue: Independence Hall Dining Hall
⏰Time: This and Every Sunday | 6PM

Let’s start your university journey RIGHT!
#TLS #OurYearOfDivineHelp #Shepherdites #SundayService
'''

wait_time = 7
tab_close = True
close_time = 10


try:
    # Send the image with a caption
    counter = 0
    for person in data:
        current_time = time.localtime()
        current_time_str = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        msg = 'Hello!!! '+data[person] + '\n' + rtm_msg

        try:
            pwk.sendwhats_image(person, img, msg, wait_time=12, tab_close=True, close_time=12)

            counter += 1
            print(f"Image to {data[person]} sent successfully! Number: {counter}")
        except Exception as e:
            print(f'{e} has occured')

        with open(sent, 'a') as file:
            # Write the new content to the file
            file.write(f"{person} - {data[person]}")

        with open(log, 'a') as file:
            # Write the new content to the file
            file.write(f"{current_time_str} - {person} - {data[person]}")

        time.sleep(5)
    print('all done!!!')
except Exception as e:
    print(f"An error occurred: {e}")

