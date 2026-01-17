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
                    
                    line = line.replace('\n','').split(' ')
                    print(line)
                    self.cleaned_data[line[0]] = line[1]
                    
        except Exception as e:
            print(f"There was an error: {e}")

        print(lis, 'lis')
        
        
        print(self.cleaned_data, 'cleaned')
        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\ofec_cleaned.txt'

cleaner = Cleaner(file)
data = cleaner.clean()


rtm = '''!!!IT'S REVIVAL TENT MEETING!!!
This Sunday | 2nd November, 2025
Kindly join us this Sunday at 4PM for our Revival Tent Meeting 
at Indece Dining Hall, KNUST.

I’d love for you to be there.
Come and worship with us, listen to spirit filled messages and 
experience a divine awakening!

Call 0558899273 For More Enquiries
#RTM #TLS #Shepherdites'''

img = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\revival.jpg'


wait_time = 30
tab_close = True
close_time = 30


try:
    # Send the image with a caption
    counter = 0
    for person in data:
        current_time = time.localtime()
        current_time_str = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        msg = 'Hello '+data[person]+' \n'+ rtm
        pwk.sendwhats_image(person, img, msg, wait_time=20, tab_close=True, close_time=10)

        counter += 1
        print(f"Image to {data[person]} sent successfully! Number: {counter}")
        
        with open('ofec_sent.txt', 'a') as file:
            # Write the new content to the file
            file.write(f"{data[person]} - {person}\n")

        with open('log.txt', 'a') as file:
            # Write the new content to the file
            file.write(f"{current_time_str} - {person} - {data[person]}\n")

        time.sleep(5)
    print('all done!!!')
except Exception as e:
    print(f"An error occurred: {e}")
