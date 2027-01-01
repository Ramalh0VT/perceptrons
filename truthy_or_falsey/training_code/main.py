import random
from time import sleep

def set_array_with_two_randomized_values():

    array = []

    for _ in range(2):
        array.append(random.randint(-10, 10))

    return array

class ai():
    def __init__(self):
        self.weights = set_array_with_two_randomized_values()
        self.bias = random.randint(-10, 10)
     
    def weighted_sum(self):
       return self.weights[0] * inputs[0] + self.weights[1] * inputs[1] + self.bias
  
    def act_in_step_function(self):

        sum = self.weighted_sum()

        if sum >= 1:
            return 1

        else:
            return 0

    def step_function(self):
        
        if self.act_in_step_function():
            return True
        else:
            return False

    def get_weights(self):
        return self.weights


inputs = set_array_with_two_randomized_values()

def attempt_to_read_current_ai():
    try:
        with open()

    catch:
        pass

while True:
    
    
    current_ai = ai()
    
    result = current_ai.step_function()

    if result == True:

        with open("current_best_ai.txt", "w") as f:
            f.write(current_ai.get_weights())
        
        inputs = set_array_with_two_randomized_values()

    sleep(1)
    
