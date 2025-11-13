import sys
import copy
first_player = 'computer'
version = 'standard'


class nim():
    def __init__(self, red_pile, blue_pile, version, first_player):
        self.red_pile = int(red_pile)
        self.blue_pile = int(blue_pile)
        self.version = version
        self.score = 0
        self.end = 0
        self.cur_player = first_player
       
    def two_blue(self):
        self.blue_pile = (self.blue_pile) - 2
        self.is_over()
        return self
    
    def two_red(self):
        self.red_pile = (self.red_pile) - 2
        self.is_over()
        return self
        
    def one_blue(self):
        self.blue_pile = (self.blue_pile) - 1
        self.is_over()
        return self
        
    def one_red(self):
        self.red_pile = (self.red_pile) - 1
        self.is_over()
        return self 
        
    def get_red(self):
        return self.red_pile
        
    def get_blue(self):
        return self.blue_pile 
    
    def swap_player(self):
        if(self.cur_player == 'computer'):
            self.cur_player = 'human'
        else:
            self.cur_player = 'computer'
            
    def is_over(self):
        if self.red_pile <= 0 or self.blue_pile <= 0:
            self.get_score()
            self.end = 1
        else:
            self.end = 0
    
    def is_red_one(self):
        if(self.red_pile == 1):
            return True
        else:
            return False
        
    def is_blue_one(self):
        if(self.blue_pile == 1):
            return True
        else:
            return False
    
    def get_score(self):
        if self.version == 'misere':
            self.score = self.blue_pile * 3 + self.red_pile * 2
        else:
            self.score = -self.blue_pile * 3 - self.red_pile * 2
    
    def __str__(self):
        return f"\nIt is the {self.cur_player} player's turn. \nBlue pile has {self.blue_pile} marbles left. \nRed pile has {self.red_pile} marbles left.\n"
    


def expand_states(state):
    empty_state = nim(0, 0, version, first_player)
    states = [empty_state, empty_state, empty_state, empty_state]
    state1 = copy.copy(state)
    state2 = copy.copy(state)
    state3 = copy.copy(state)
    state4 = copy.copy(state)
    if(state.end != 1):
        if(version == 'standard'):
            for x in range(4):
                if(x == 0  and not state.is_red_one()):
                    states[0] = (state1.two_red())
                elif(x == 1  and not state.is_blue_one()):
                    states[1] = (state2.two_blue())
                elif(x == 2):
                    states[2] = (state3.one_red())
                elif(x == 3):
                    states[3] = (state4.one_blue())
        else:
            for x in range(4):
                if(x == 0):
                    states[0] = (state1.one_blue())
                elif(x == 1):
                    states[1] = (state2.one_red())
                elif(x == 2 and not state.is_blue_one()):
                    states[2] = (state3.two_blue())
                elif(x == 3 and not state.is_red_one()):
                    states[3] = (state4.two_red())           
    return states
            
def min_max_alg(game, depth):    
    state = copy.copy(game)
    best_move = 0
    paths = []
    for x in expand_states(state):
            paths.append(min_val(copy.copy(x), depth - 1, -sys.maxsize, sys.maxsize))
            
    v = paths[0]
    print(paths)
    for i in range(len(paths)):
        if(paths[i] == 0):
            continue
        if(paths[i] > v):
            v = paths[i]
            best_move = i
    return best_move
        

def max_val(state, depth, alpha, beta):
    global version
    
    state.is_over()
    if(state.end == 1 or depth == 0):
        if(version == 'misere'):
            return util_est_misere(state)
        else:
            return util_est_stand(state)
            
    v = -sys.maxsize
    for x in expand_states(state):
        v = max(v, min_val(copy.copy(x), depth - 1, alpha, beta))
        if(v >= beta):
            return v
        alpha = max(alpha, v)
    return v

def min_val(state, depth, alpha, beta):
    global version
    
    state.is_over()
    if(state.end == 1 or depth == 0):
        if(version == 'misere'):
            return util_est_misere(state)
        else:
            return util_est_stand(state)
        
    v = sys.maxsize
    for x in expand_states(state):
        v = min(v, max_val(copy.copy(x), depth - 1, alpha, beta))
        if(v <= alpha):
            return v
        beta = min(beta, v)
    return v

def computer_turn(play, depth):
    global version
    move = min_max_alg(play, depth)
    if(version == 'standard'):
        if(move == 0):
            print("The computer player removed two red marbles.")
            play.two_red()
        elif(move == 1):
            print("The computer player removed two blue marbles.")
            play.two_blue()
        elif(move == 2):
            print("The computer player removed one red marble.")
            play.one_red()
        elif(move == 3):
            print("The computer player removed one blue marble.")
            play.one_blue()
    else:
        if(move == 0):
            print("The computer player removed one blue marble.")
            play.one_blue()
        elif(move == 1):
            print("The computer player removed one red marble.")
            play.one_red()
        elif(move == 2):
            print("The computer player removed two blue marbles.")
            play.two_blue()
        if(move == 3):
            print("The computer player removed two red marbles.")
            play.two_red()
            
        

    
def util_est_stand(state):
    util_state = state.blue_pile * 3 + state.red_pile * 2
    return util_state

def util_est_misere(state):
    util_state = -state.blue_pile * 3 - state.red_pile * 2
    return util_state


def main():
    global first_player
    global version
    
    red_pile = sys.argv[1]
    blue_pile = sys.argv[2]
    depth = sys.maxsize
    if(len(sys.argv) >= 4):
        if(sys.argv[3] == 'standard'):
            version = sys.argv[3]
        elif(sys.argv[3] == 'misere'):
            version = sys.argv[3]
    if(len(sys.argv) >= 5):
        if(sys.argv[4] == 'human'):
            first_player = sys.argv[4]
        elif(sys.argv[4] == 'computer'):
            first_player = sys.argv[4]
        else:
            depth = int(sys.argv[4])
            first_player = 'computer'
    if(len(sys.argv) == 6): 
        depth = int(sys.argv[5])
    
    if(version != 'standard' and version != 'misere'):
        exit()
    play = nim(red_pile, blue_pile, version, first_player)
    print(f"You are playing a {version} game with a red pile of size {red_pile}, a blue pile of size {blue_pile}, where the {first_player} goes first. ")
    
    
    while(play.end != 1): 
        print(play)
        if(play.cur_player == 'human'):
            print("Type the number of your move: ")
            print("1. Remove 1 blue marble.")
            print("2. Remove 1 red marble")
            if(play.is_blue_one() == False):        
                print("3. Remove 2 blue marbles")
            if(play.is_red_one() == False):
                print("4. Remove 2 red marbles")
            sel_move = input()
            if(sel_move == '4'):
                play.two_red()
            elif(sel_move == '2'):
                play.one_red()
            elif(sel_move == '3'):
                play.two_blue()
            elif(sel_move == '1'):
                play.one_blue()
            else:
                print("Incorrect move selection. Try again")
                continue
        else:
            computer_turn(play, depth)
        play.swap_player() 
        play.is_over()
    
    
    if(play.version == 'standard'):
        print(f"{play.cur_player} player lost with a score of {play.score}.")
    else:
        print(f"{play.cur_player} player won with a score of {play.score}.")
            
    
main()