class parrot:
    def fly(self):
        print('parrot can fly')
    def swim(self):
        print('parrot cant swim')
class penguin:
    def fly(self):
        print('penguin cant fly')
    def swim(self):
        print('penguin can swim')
def test(bird):
    bird.fly()
    bird.swim()

obj=parrot()
test(obj)
obj1=penguin()
test(obj1)