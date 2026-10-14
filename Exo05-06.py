class Animal() :
    def __init__(self, initial_joy = 5, initial_sleep_need = 0):
        self.joy = initial_joy
        self.max_stats = 10
        self.hunger = 0
        self.sleep_need = initial_sleep_need

    def feed(self):
        if self.sleep_need < self.max_stats:
            self.sleep_need +=1
            self.hunger -=2
        if self.sleep_need >= self.max_stats:
            self.sleep_need = self.max_stats
        if self.hunger < 0:
            self.hunger = 0

    def pet(self) :
        self.joy += 3
        self.hunger +=1
        if self.joy > self.max_stats :
            self.joy = self.max_stats            
        if self.hunger > self.max_stats :
            self.hunger = self.max_stats

    def play(self):
        self.joy += 4
        self.hunger +=2
        self.sleep_need +=4
            
        if self.hunger > self.max_stats :
            self.hunger = self.max_stats
        if self.joy > self.max_stats :
            self.joy = self.max_stats
        if self.sleep_need > self.max_stats :
            self.sleep_need = self.max_stats

    def sleep(self):
        self.sleep_need -=3
        self.joy -=2
        if self.sleep_need < 0:
            self.sleep_need =0
        if self.joy < 0 :
            self.joy =0

cat = Animal()

for _ in range(3):
    cat.pet()
for _ in range(2):
    cat.feed()

print(f"The cat joy is : {cat.joy}")
print(f"The cat hunger level is : {cat.hunger}")

dog  = Animal()
while dog.sleep_need < 10 :
    dog.play()
print(f"dog's joy : {dog.joy}\ndog's hunger :  {dog.hunger}")
dog.pet()
dog.feed()
print(f"dog's joy : {dog.joy}\ndog's hunger :  {dog.hunger}")