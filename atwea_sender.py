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
                    print(line, 'first line')
                    line = line.split()
                    print(line,'second')
                    if len(line) > 2:
                        line = line[:2]

                    k = line

                    print(k)
                    l = []
                    for i in k:
                        if i not in string.ascii_letters and len(i) < 3:
                            pass
                        else:
                            if i[0] == '0':
                                i = i.replace(i[0],'+233', 1)
                            if len(i) == 9 and i.isnumeric():
                                i = '+233' + i
                                print(i)
                            l.append(i)
                    self.cleaned_data[l[0]] = l[1]
                    l = []
        except Exception as e:
            print(f"There was an erro: {e}")

        print(lis, 'lis')
        
        
        print(self.cleaned_data, 'cleaned', c)
        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\atwea.txt'

cleaner = Cleaner(file)
data = cleaner.clean()



atwea_msg = '''Prayerfest 2025 At Atwea Mountains
Theme: THE IMPOSSIBLE MADE POSSIBLE!!

Date: 5th - 7th September 2025
🔰Click Here To Register🔰 
(https://forms.gle/XSZe2y6d3PVWMZvs9)

*Payment Details*
Amount: GHC 53.00
Number: 0535009012
Name: Derrick Edem Kpodo

Come for your breakthrough. Spread the word, someone you 
invite might just receive their miracle! 

Call 0558899273 For More Enquiries
#TLS #Atwea #Shepherdites #Prayerfest '''


img = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\atwea.jpg'

wait_time = 7
tab_close = True
close_time = 10


try:
    # Send the image with a caption
    counter = 0
    for person in data:
        current_time = time.localtime()
        current_time_str = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        msg = 'Hello!!! '+data[person]+ '\n'+atwea_msg
        try:
            pwk.sendwhats_image(person, img, msg, wait_time=10, tab_close=True, close_time=10)

            counter += 1
            print(f"Image to {data[person]} sent successfully! Number: {counter}")
        except Exception as e:
            print(f'{e} has occured')
        
        with open('sent_list.txt', 'a') as file:
            # Write the new content to the file
            file.write(f"{data[person]} - {person}\n")

        with open('log.txt', 'a') as file:
            # Write the new content to the file
            file.write(f"{current_time_str} - {person} - {data[person]}\n")

        time.sleep(5)
    print('all done!!!')
except Exception as e:
    print(f"An error occurredkk: {e}")

