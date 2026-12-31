import base64
import ast
# 1. Rename payload.vbs to payload.txt
# Decode Set A = Create object we found that A.Text is in base64
# 2. Copy the base64 string and paste it in base64.txt

# 3. Run this script, opens the file and read it.
with open("base64.txt", "r", encoding="utf-8", errors="ignore") as file:
    content = file.read()

# Get the base64 string and decoded it.
decoded = base64.b64decode(content).decode('utf-8', errors='ignore')

# Write the result in arrays.txt, so we can manipulate the file by hand.
with open("arrays.txt", "w", encoding="utf-8", errors="ignore") as file:
    file.write(decoded)

# 4. Prepare dataset deleting modifying the result and 
# left the input as [ 1, 2, 3, ...] + 123 leaving the array, operation and key respectively.
# you can comment the code before run this part so you cannot overwrite the file.
with open("arrays.txt", "r", encoding="utf-8", errors="ignore") as file:
    hidden = ""
    for num_line, line in enumerate(file, start=1):
        line = line.strip()

        if not line:
            continue

        array_str, option, key_str = line.rsplit(maxsplit=2)
        num = ast.literal_eval(array_str)
        key = int(key_str)

        match option:
            case "+":
                hidden += "".join(chr((n + key) % 256) for n in num)
            case "-":
                hidden += "".join(chr((n - key) % 256) for n in num)
            case "*":
                hidden += "".join(chr((n * key) % 256) for n in num)
            case "^":
                hidden += "".join(chr((n ^ key) % 256) for n in num)
            case _:
                print("Operación no válida")
        print(f"Line {num_line}: ")

with open("layer3.txt", "w", encoding="utf-8") as salida:
    salida.write(hidden)

# On layer 3 we will get something like this:

"""
Set b=CreateObject("ADODB.Stream"):b.Type=2:b.CharSet="us-ascii":b.Open:b.WriteText(CreateObject("WScript.Network").ComputerName):b.Position=0:b.Type=1:b.Position=0
Set n=CreateObject("Msxml2.DOMDocument.3.0").CreateElement("base64"):n.dataType="bin.base64":n.nodeTypedValue=b.Read
'n.text

Set r=New RegExp
' length = 36
r.Pattern="^....................................$":If Not r.Test(n.text)then WScript.Quit:End If
r.Pattern="^[MSy][FfK][ERT][yCM][efI][{31][KeN][jIS][Uol][z5j][}TR][DNV][4Qj][kY_][{Qw][Qz9][R{h][UF_][9Ns][l7W][SQI][lPb][9ZQ][QTJ][Y97][Ei3][IKL][x0U][iUX][FOE][QnU][xL8][RT_][lkL][d}q][9Sa]$":If Not r.Test(n.text)then WScript.Quit:End If
r.Pattern="^[{Sp][F7H][R1t][CHG][ze5][1na][D7N][jGJ][U}r][kBj][RSq][ZEN][3WQ][k9q][Kw9][XzV][WkR][FLi][m94][HW2][dQT][r{l][9}t][tpT][B8Y][A13][TI0][M7x][EZU][yFb][Quh][BRx][TsA][kQJ][3Xd][r39]$":If Not r.Test(n.text)then WScript.Quit:End If
r.Pattern="^[WoS][cFe][_yR][CzE][Xce][1HN][OYN][vTj][uDU][MYj][Rr7][GN4][tEQ][8kd][wnr][zpI][5Ra][F2x][9hP][xeW][9JQ][lRF][9ai][j7T][UVY][c3F][enI][fwx][vUH][xXF][Q1{][EVx][5TX][Fki][Zdw][of9]$":If Not r.Test(n.text)then WScript.Quit:End If

MsgBox("Correct!")

"""

# This means that we were able to decode the layer.
# The last thing to do is to get the characters for the flag.
# The regex patterns expect a 36 character string and 
# then check each character against a list for each character. 
# Since each character is checked 3 times, 
# and all checks have to match for the input to be accepted, 
# the correct character is the character in all check lists.
# For example, [MSy] [{Sp] [WoS] this means the character has to be S
#  as it is the only reappearing character.

# The result is SFRCe1NjUjRNQkwzRF9WQl9TY3IxUFQxTkd9 we can decode this (base 64) and get the flag.