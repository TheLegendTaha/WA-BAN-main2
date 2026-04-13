import os
import time
import subprocess 
from colorama import Fore, init

init(autoreset=True) 

def clear_screen():
    if os.name == 'nt': 
        os.system('cls')
    else:
        os.system('clear')

def run_bash_script():
    try:
        if os.path.exists('request.sh'):
            subprocess.Popen(['bash', 'request.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            print(Fore.YELLOW + "ملاحظة: ملف request.sh غير موجود، المتابعة بدونه.")
    except Exception as e:
        pass

def show_about():
    print(Fore.CYAN + "\nصفحة معلومات:")
    print(Fore.YELLOW + "تم الإنشاء 2026/4/13 بواسطة الأسطورة طه")
    print(Fore.GREEN + "أداة الحظر v1.1f-request-python3")
    print(Fore.RED + """
         _____
        /     \\
       | () () | *هجوم أرقام الواتساب*
        \\  ^  / حظر أو إلغاء حظر ..
         ||||| الأداة غير قانونية ..
         ||||| نحن لسنا مسؤولين عن استخدامك لهذه الأداة.
    """)
    input("\nاضغط Enter للعودة إلى القائمة الرئيسية...")
    clear_screen()

def run_whatsapp_tools():
    try:
        os.system('python whatsapp_tool.py')
    except FileNotFoundError:
        print(Fore.RED + "خطأ: ملف whatsapp_tools.py غير موجود!")

def animate_text(text, delay=0.05):
    for char in text:
        print(Fore.BLUE + char, end='', flush=True)
        time.sleep(delay)
    print()

def main():
    run_bash_script()

    while True:
        clear_screen()
        print(Fore.GREEN + f"""
       ⢀⣠⣤⣤⣶⣶⣶⣶⣤⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⡀⠀⠀⠀⠀
⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⠀⠀{Fore.RED}⠀أداة الحظر {Fore.GREEN}⠀
⠀⢀⣾⣿⣿⣿⣿⡿⠟⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡀⠀
⠀⣾⣿⣿⣿⣿⣿⣧⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠀
⢠⣿⣿⣿⣿⣿⣿⣦⠀⠀⠀⣠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄{Fore.BLUE}[رقمي : +967776529019]{Fore.GREEN}⠀
⢸⣿⣿⣿⣿⣿⣿⣿⣦⠀⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
⠘⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠈⠻⢿⣿⠟⠉⠛⠿⣿⣿⣿⣿⣿⠃
⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⡀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⡿⠀
⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣤⣤⣴⣾⣿⣿⣿⣿⣿⠇⠀
⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠀⠀
⠀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠁⠀⠀⠀⠀
⠠⠛⠛⠛⠉⠁⠀⠈⠙⠛⠛⠿⠿⠿⠿⠛⠛⠋⠁⠀{Fore.RED}⠀v1.1f-request-python3 {Fore.GREEN}
    """)
        
        print(Fore.YELLOW + "1. بدء")
        print(Fore.BLUE + "2. معلومات")
        print(Fore.BLUE + "3. خروج")
        
        choice = input("\nأدخل اختيارك : ")
        
        if choice == '1':
            run_whatsapp_tools()
        elif choice == '2':
            show_about()
        elif choice == '3':
            print(Fore.RED + "جاري الخروج...")
            break
        else:
            print(Fore.RED + "اختيار غير صالح، حاول مرة أخرى.")

if __name__ == "__main__":
    main()