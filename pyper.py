'''import pyperclip
pyperclip.copy('Hello world!')
print(pyperclip.paste())'''

'''import pyperclip 
print(pyperclip.paste())'''

import pyperclip
text = pyperclip.paste()
lines=text.split('\n')
for i in range(len(lines)):
    lines[i]='* ' + lines[i]
text='\n'.join(lines)
pyperclip.copy(text)
print(text)