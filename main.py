class Pet:
    def __init__(self, name, type, hunger=True, energy=100, happiness=False):
        self.name = name
        self.type = type
        self.hunger = hunger
        self.energy = energy
        self.happiness = happiness

    def feed(self):
        feed_ = input(f"\nWant to feed your: {self.name}? (Yes/No): ").lower()

        if self.energy < 100:
            if feed_ == "yes":
                self.hunger = False
                self.energy = 100

            elif feed_ == "no":
                print("See status for hunger check...")

            else:
                print("Choose valid options!")

        elif self.energy == 100:
            print(f"\n{self.name} is full of energy!")

        return self.hunger, self.energy

    def play(self):
        play_ = input(f"Want to play with {self.name}: ").lower()

        if self.energy < 30:
            print(f"\n{self.name} dont have enough energy to play!")
            return

        else:
            if play_ == "yes":
                self.happiness = True
                self.energy = 60
                print(f"\nYour pet {self.name} is enjoying")

            elif play_ == "no":
                return

            else:
                print("Invalid input!")

        return self.happiness, self.energy

    def sleep(self):
        sleep_ = input(f"\nWant to sleep your {self.type}: ").lower()

        if sleep_ == "yes":
            self.energy = 100
            print(f"\n{self.name} is sleeping")

        elif sleep_ == "no":
            return

        else:
            print("Option not found!")

        return self.energy

    def show_status(self):
        print(f"\nPet is {self.type}")
        print(f"Name is {self.name}")
        print(f"Pet hunger: {self.hunger}")
        print(f'Pet happiness: {self.happiness}')
        print(f"Pet energy: {self.energy}")

def main():
    print("Welcome to digital pet simulator!")

    cat = r"""
         /\_/\
        ( o.o )
         > ^ <
        """

    dog = r"""
         / \__
        (    @\___
         /         O
        /   (_____/
        /_____/   U
        """

    rabbit = r"""
        (\_/)
        (o.o)
        / >🌿
        """

    while True:
        name = input("Enter your pet name: ")
        type = input("Enter animal type: ").lower() #In this version we only have cat,dog and rabbit
        if name == "" or type == "":
            print("Enter fields please!")
        elif type not in ['cat','dog','rabbit']:
            print("Choose valid options!")
        else:
            pet = Pet(name=name, type=type)
            break

    while True:
        if type == "cat":
            print(cat)
        elif type == "dog":
            print(dog)
        elif type == "rabbit":
            print(rabbit)

        print("\n1.Feed your pet.")
        print("2.Play with your pet.")
        print("3.Let your pet sleep.")
        print("4.See pet status.")
        print("5.Exit.")
        user = int(input("Enter your option: "))

        if user == 1:
            pet.feed()

        elif user == 2:
            pet.play()

        elif user == 3:
            pet.sleep()

        elif user == 4:
            pet.show_status()

        elif user == 5:
            print("Thanks for coming")
            break

        else:
            print("Option not found!")

if __name__ == "__main__":
    main()