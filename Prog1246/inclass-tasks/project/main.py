import os 
STU_REC = "studentinfo.txt"
idlen = 6
name_len = 20
email_len = 25
program_len = 10
    
def main():
    print("=== MENU ====")
    print("1. Add records")
    print("2. View records")
    print("3. Search Record by ID")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Exit")
    return


def name_constraints():
    
    STU_REC = "studentinfo.txt"
    id_len = 6
    name_len = 20
    email_len = 25
    program_len = 10
    return

def format_records(sid,name,email,program):
    return(f"{sid:<{idlen}}{name:<{name_len}}"
           f"{email:<{email_len}}{program:<{program_len}}")
    
    
def parse_records(line):
    sid = line[0:idlen].strip()
    name = line[idlen:idlen + name_len].strip()
    email = line[idlen + name_len: idlen + name_len + email_len].strip()
    program = line[idlen + name_len + email_len].strip()
    return sid, name, email, program


def load_records():
    try:
        with open(STU_REC,"r") as f:
            return[line.rstrip("\n") for line in f if  line.strip()]
    except FileNotFoundError:
        return[]
    except OSError as e:
        print("File Error:{e}")
        return[]
    

def save_records(records):
    try:
        with open(STU_REC + ".tmp", "w") as f:
            for r in records:
                f.write(r+"/n")\
        os.replace(STU_REC + " .tmp", STU_REC)
        return True
    except OSError as e:
        print(f"Could not save file: {e}")
        return False