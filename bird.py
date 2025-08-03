class bird:
    def __init__(self):
        print("Bird")
    def whoisthis(self):
        print("The Bird is Ready")  
    def swim(self):
        print("Swim Faster")  
class penguin(bird):
    def __init__(self):
        super().__init__()
        print("Penguin")
    def whoisthis(self):
         print("The Penguin is Ready")
    def run(self):
            print("Run Faster")
Object = penguin()
Object.whoisthis() 
Object.run() 
Object.swim()


