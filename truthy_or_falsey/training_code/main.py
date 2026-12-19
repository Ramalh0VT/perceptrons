import random

def randomize_values_for_attributes_that_need_them():
    array = []

    for _ in range(2):
        array.append(random.randint(-10, 10))

    return array

def set_inputs():

    inputs = randomize_values_for_attributes_that_need_them()  
    
    return inputs

inputs = set_inputs()

class ai():

    def __init__():
        self.weights = randomize_values_for_attributes_that_need_them()
        self.bias = random.randin(-10, 10)
    
    def get_sum(inputs):
        sum = return_sum(inputs)

        if sum >= 1:
            return 1

        else:
            return 0

    def return_sum(inputs):
        return self.weights[1] * inputs[1] + self.weights[2] * inputs[2] + self.bias

    def activation_function():
        



        

    
