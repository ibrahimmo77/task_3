class voting_system:
    maxname = None
    maxcount = 0
    def __init__(self, name):
        self.name = name 
        self.__count =0
    def add_candidate(self):
        print(f"candidate name is {self.name}")  

    def remove_candidate(self): 
        self.name = None  
        print(f"candidate deleted ")

    def vote_to_candidate(self, newname):
        if self.name == newname :
            self.__count +=1 
           
        else :
            self.name = newname
            self.__count = 1

    def display_the_winner(self):
        if self.__count > voting_system.maxcount :
                voting_system.maxcount = self.__count
                voting_system.maxname = self.name 
        print(f"the winner is {voting_system.maxname} and number of votes = {voting_system.maxcount}")           
   
Name1 = voting_system("hamdy")
Name1.add_candidate()
Name1.vote_to_candidate("hamdy")
Name1.vote_to_candidate("hamdy")
Name1.vote_to_candidate("hamdy")
#Name1.vote_to_candidate("hamdy")
Name1.display_the_winner()


Name2 = voting_system("ibra")
Name2.add_candidate()
Name2.vote_to_candidate("ibra")
Name2.vote_to_candidate("ibra")
Name2.vote_to_candidate("ibra")
#Name2.vote_to_candidate("ibra")

Name2.display_the_winner()