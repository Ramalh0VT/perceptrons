import random

def set_array_with_two_randomized_values():
    array = []

    for _ in range(2):
        array.append(random.randint(-10, 10))

    return array

def set_inputs():

    inputs = set_array_with_two_randomized_values() 
    
    return inputs

inputs = set_inputs()

class ai():

    def __init__():
        self.weights = set_array_with_two_randomized_values()
        self.bias = random.randint(-10, 10)
    
    def act_in_step_functions()

    def act_in_step_function(inputs):
        sum = weighted_sum(inputs)

        if sum >= 1:
            return 1

        else:
            return 0

    def weighted_sum(inputs):
        return self.weights[1] * inputs[1] + self.weights[2] * inputs[2] + self.bias

    def activation_function():
        



        

    
