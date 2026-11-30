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
    sid = line[0:idlen]
