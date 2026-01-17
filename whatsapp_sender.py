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
                    print(line, 'first line')
                    line = line.split()
                    print(line,'second')
                    try:
                        if len(line) == 1:
                            line = line[0].split('-')
                    except Exception as e:
                        print(e)
                    k = []
                    for i in line:
                        print(line)
                        if i.isalpha() or i.isdigit():
                            k.append(i)
                    if k[0].isdigit() and len(k) == 2:
                        k[0],k[1] = k[1], k[0]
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
                    self.cleaned_data[l[1]] = l[0]
                    l = []
        except Exception as e:
            print(f"There was an erro: {e}")

        print(lis, 'lis')
        
        
        print(self.cleaned_data, 'cleaned')
        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\data.txt'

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

atwea_msg = '''Prayerfest 2025 At Atwea Mountains
Theme: THE IMPOSSIBLE MADE POSSIBLE!!

Date: 5th - 7th September 2025
🔰Click Here To Register🔰 
(https://forms.gle/XSZe2y6d3PVWMZvs9)

Call 0558899273 For More Enquiries

Come for your breakthrough. Spread the word, someone you invite might just receive their miracle! 
#TLS #Atwea #Shepherdites #Prayerfest '''

kot_msg = '''🔥 SPECIAL INVITE – REVIVAL TENT MEETING 🔥

You are specially invited to a life-impacting service on Relationship & Marital Wisdom at INDECE Dining Hall, KNUST, Kumasi.

God is set to release wisdom for building purposeful and godly relationships. Don’t miss this divine encounter.

🕕 Time: 6:00 PM
📍 Venue: INDECE Dining Hall, KNUST – Kumasi'''

img = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\bus_kotei.jpeg'
kot = 'C:\\Users\\akeyd\\MyProjects\\SNI\\images\\RTM.jpg'

wait_time = 7
tab_close = True
close_time = 10


try:
    # Send the image with a caption
    counter = 0
    for person in data:
        current_time = time.localtime()
        current_time_str = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        msg = 'Hello!!! '+data[person]+ '\n'+kot_msg
        try:
            pwk.sendwhats_image(person, kot, atwea_msg, wait_time=12, tab_close=True, close_time=12)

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

