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
                    if l[0] not in self.cleaned_data:
                        self.cleaned_data[l[1]] = l[0]
                    l = []
        except Exception as e:
            print(f"There was an erro: {e}")

        print(lis, 'lis')
        
        
        print(self.cleaned_data, 'cleaned', len(self.cleaned_data))
        return self.cleaned_data

file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\first\\first.txt'
c_file = 'C:\\Users\\akeyd\\MyProjects\\SNI\\first\\first_cleaned.txt'
cleaner = Cleaner(file)
data = cleaner.clean()

for person in data:
    with open(c_file, 'a') as file:
        # Write the new content to the file
        file.write(f"{person} {data[person]}\n")