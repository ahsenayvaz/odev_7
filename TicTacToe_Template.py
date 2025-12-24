###
# Start by readying the instructions in the Jupyter Notebook Template in TicTacToe_Template.ipynb
###

from is_lcs.Agents import BaseRule, LCSBaseAgent
import numpy as np

class Rule(BaseRule):
    def __init__(self, rng: np.random.Generator, encoding: str = None, action: int = None, fitness: float = None,
                 matched: float = 0.0):
        super().__init__(rng, encoding, action, fitness, matched)

    def generate(self, encoding):
        """Generate a new Classifier

        Args:
            encoding (str): board state

        Returns:
            encoding: the new rule
            action: corresponding action

        TODO:
            - generate the new according
        """

        new_encoding = "#########"
        action = 1


        

        return new_encoding, action


    def crossover(self, other: "Rule", p_cross: float) -> "Rule":
        """
        Crossover Operator generates 2 new offspring from 2 parent individuals
        Args:
            self:       first rule
            other:      second rule
            p_cross:    crossover probability

        Returns
            child1, child2: newly generated children of the crossover operator

        TODO:
            - implement crossover operator
            - child needs to be made up only from parts of the parents
            - specific crossover method is up to you to decide
            
        """
        encodings = [list(x) for x in (self.encoding, other.encoding)]


        child1 = Rule(self.rng, "#########", 0)
        child2 = Rule(self.rng, "#########", 0)

        return child1, child2

    def mutate(self, p_enc, p_action):
        """
        Mutation Operator changes one individual
        Args:
            self:       rule to be mutated
            p_enc:      probability for mutating the action
            p_action:   probability for mutating a gene in the rule

        TODO:
            - implement Mutation operator

        """
        encoding = list(self.encoding)
        

        self.encoding = "".join(encoding)

    def generalize(self, p_gen):
        """
        This function generalizes a rule by adding dont cares (#) with the probability p_gen
        Args:
            p_gen: probability for generalizing a gene in a rule

        TODO:
            - implement generalization
        """

        encoding = list(self.encoding)
        

        self.encoding = "".join(encoding)

    def update_fitness(self, reward: float, beta: float = 0.5):
        """
        This function updates the fitness of the rule self

        Args:
            reward: reward gained from the environment
            beta: Learning Rate 

        TODO:
            - Update the self.fitness accordingly
        """
        # times the rule matched a situation is increased
        self.matched += 1


        self.fitness = self.fitness

    def matches(self, input_encoding: str) -> bool:
        """
        This 
        Args:
            input_encoding:     a str encoding of the boardstate e.g. 'X__XO___O'
        
        Returns: 
            True:    if input_encoding matches self.encoding
            False:   else

        TODO:
            - compare the encodings and return accordingly
        """

        return False



class LCSAgent(LCSBaseAgent):
    def __init__(self, seed=None, debug=False) -> None:
        super().__init__(seed, debug)
        self.rules = [Rule(rng=self.rng) for _ in range(self.size*2//3)]

        """
        Parameter initialisation
        beta:           Learning Rate
        child_fraction: Specifies, how many children are generated in relation to the population size 
                        For example, setting child_fraction to 1 creates as many children 
                        as there are individuals in the population.
        p_enc:          Probability for mutating the Encoding of a rule
        p_action:       Probability for mutating the action of a rule
        p_cross:        Crossover Probability
        p_gen:          Probability for Generalization

        TODO:
            - Choose parameters that work for your LCS
        """

        self.beta = self.rng.random()
        self.child_fraction = self.rng.random()
        self.p_enc = self.rng.random()
        self.p_action = self.rng.random()
        self.p_cross = self.rng.random()
        self.p_gen = self.rng.random()

    def select_parents(self, rng, num, k=3):
        '''
        Parent Selection Operator

        Args:
            rng:    random operator
            num:    number of selected parents
            k:      tournament size

        TODO:
            - Implement your parent selection operator
        '''

        selected = num*[None]
        selected = self.rules[:num]
        

        return selected

    def trim(self):
        '''
        This function prunes the rule set down. It is comparable to the environment selection in an EA.

        TODO:
            - Pick the rules that will go into the next population without exceeding the population size
        '''


        self.rules = self.rules

    def match_set(self, board_encoding: str) -> list:
        """
        return a list of all rules in self.rules that match given encoding
        """
        return [rule for rule in self.rules if rule.matches(board_encoding)]
    

    def action_dictionary(self, board_encoding: str) -> dict:
        """
        return a dict (Hashmap) where the keys are actions(int)
        and the values are lists of the rules that match the given 
        encoding and the key as their action
        (the action set will be one of those lists)
        e.g. {1: [rule1, rule2...], 4: [rule3, ...], ...}

        Args:
            board_encoding: a str encoding of the boardstate e.g. 'X__XO___O'

        Returns:
            action_dictionary: 

        TODO:
            - for each rule in the match set, add it to the correct action in the dictionary
            
        """
        match_set = self.match_set(board_encoding)
        action_dictionary = {}



        return action_dictionary

    def select_action(self, board_encoding) -> int:
        """
        You are given a board encoding and need to return the corresponding action of the rule_set

        Args:
            board_encoding: a str encoding of the boardstate e.g. 'X__XO___O'

        Return: 
            best_action: The action with the highest average fitness of all matching rules with that action.

        TODO: 
            - find and return the best action
            - handle the case where the match set is empty
        """

        action_dictionary = self.action_dictionary(board_encoding)
        best_fit = None


        best_action = self.rng.integers(0,9)

        


        return best_action