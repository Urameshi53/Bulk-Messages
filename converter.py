import csv
import string

wrong_nums = [
        ["Name", "Number"],
]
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
                    #c += 1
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
                            if len(i) == 9 and i.isnumeric():
                                i = '0' + i
                                print(i)
                            l.append(i)
                    
                    self.cleaned_data[l[1]] = l[0]
                    c+= 1
                    l = []
        except Exception as e:
            print(f"There was an erro: {e}")

        #print(self.cleaned_data, 'cleaned')
        print(len(self.cleaned_data)==c, len(self.cleaned_data), c)
        
        return self.cleaned_data



data = [
    ["Name", "Number"],
]

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\data3.txt' # This is where the data will be changed
#file1 = 'C:\\Users\\akeyd\\MyProjects\\SNI\\sent_list.txt' # This is where the data will be changed

cleaner = Cleaner(file)
d = cleaner.clean()
#print(cleaner)
'''
c = 0
for i in d:
    c += 1
    print(i, d[i], c)

''
with open(file, 'r') as file:
    for line in file:
        line = line.replace('+233','0')
        line = line.split()
        l = [line[0],line[1]]
        data.append(l)
        
'''
for i in d:
    l = [d[i],i]
    data.append(l)


with open('people_new.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)
    #writer.writerows(wrong_nums)


print("CSV file 'people.csv' created successfully.")


#print(data)