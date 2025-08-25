import winreg, os, codecs, pyfiglet

os.system('cls')

text = pyfiglet.figlet_format("AN welcomes you to User-Assist Windows Registry Sub-Key Analyzer", font="digital")
print(text)

print("Your current working directory is: " , os.getcwd())

path=winreg.HKEY_CURRENT_USER

key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count"

read_sample = winreg.OpenKey(path, key_path)

print(f"The named values in this {key_path} path \n")

#EnumValue(): named_value, named_value_data, named_value_type 

try:
    index = 0
    
    while True:
        
        named_value, _ , _ = winreg.EnumValue(read_sample, index)
        
        if (named_value.strip().startswith("P:\\") or named_value.strip().startswith("Q:\\") or named_value.strip().startswith("R:\\") or named_value.strip().startswith("S:\\") or named_value.strip().startswith("T:\\")):
            print(f"-> {codecs.decode(named_value,"rot_13")}") #This is converting ROT-13 to human-readable text.
        
        index += 1

except OSError:
    #pass
    print("\nEnd of registry values reached.")

winreg.CloseKey(read_sample)