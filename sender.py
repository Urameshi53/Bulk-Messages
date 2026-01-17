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
        try: 
            with open(file, 'r') as file:
                for line in file:
                    line = line.replace('\n','').split(',')
                    self.cleaned_data[line[0]] = line[1]
                    
        except Exception as e:
            print(f"There was an error: {e}")

        print(lis, 'lis')
        
        
        print(self.cleaned_data, 'cleaned')
        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\data3.txt'

cleaner = Cleaner(file)
data = cleaner.clean()


SNI_msg = '''!!!SUPERNATURAL INVASION 2025!!!
Theme: Revival Fire🔥🔥🔥

📅Date: Friday, July 25th | 9PM
📱Venue: Baba Yara Sports Stadium, Kumasi (https://maps.app.goo.gl/jnDV2tAJaZKvzxe48)

🚌 Free Buses available at KNUST (parade grounds), Obuasi, KSTU, Garden City, and other campuses.
Buses will start leaving at 7pm for those on campus.

For more details, kindly call 0558899273
#SNI25 #TLS #Shepherdites #RevivalFire #KNUST'''

img = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\SNI.jpg'


wait_time = 7
tab_close = True
close_time = 10


try:
    # Send the image with a caption
    counter = 0
    for person in data:
        msg = 'Hello '+person+', it\'s time for \n'+SNI_msg
        pwk.sendwhats_image(data[person], img, msg, wait_time=7, tab_close=True, close_time=2)

        counter += 1
        print(f"Image to {person} sent successfully! Number: {counter}")
        
        with open('sent_list.txt', 'a') as file:
            # Write the new content to the file
            file.write(f"{person} - {data[person]}\n")

        time.sleep(5)
    print('all done!!!')
except Exception as e:
    print(f"An error occurred: {e}")
