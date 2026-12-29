import random
from time import sleep

def set_array_with_two_randomized_values():

    array = []

    for _ in range(2):
        array.append(random.randint(-10, 10))

    return array

class ai():

    weights = set_array_with_two_randomized_values()
    bias = random.randint(-10, 10)
    
    def step_function():
        
        if act_in_step_function():
            return True
        else:
            return False

    def act_in_step_function():

        sum = weighted_sum()

        if sum >= 1:
            return 1

        else:
            return 0

    def weighted_sum(inputs):

        return weights[1] * inputs[1] + weights[2] * inputs[2] + self.bias


inputs = set_array_with_two_randomized_values()


while True:
    current_ai = ai()

    if current_ai.step_function():
        print("It was true")

    sleep(1)
    
