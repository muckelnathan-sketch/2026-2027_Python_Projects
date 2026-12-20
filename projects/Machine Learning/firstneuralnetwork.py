import math
class neuron:
    def __init__(self,bias,activation_func, **inputs):
        self.bias = bias
        self.activation_func = activation_func
        self.inputs = inputs
        self.output = None
    def __repr__(self):
        return self.output
    def activation_function(self,input):
        if self.activation_func == "sigmoid":
            return 1/(1+math.exp(-input))
        elif self.activation_func == "ReLU":
            return 0 if input <= 0 else input
    def calculate(self,values):
        prediction = 0
        for name, weight in self.inputs.items():
            prediction += (values[name] * weight)

        prediction+=self.bias
        if self.activation_func != "None":
            self.output = self.activation_function(prediction)
            return self.activation_function(prediction)
        else:
            self.output = prediction
            return(prediction)
    def backpropagate():
        ...
neuron1 = int(input("input: "))
neuron2 = neuron(1,"None",neuron1=4)
neuron3 = neuron(3,"None",neuron1=2)
neuron4 = neuron(2,"sigmoid",neuron2=3,neuron3=4)

output1 = neuron2.calculate({"neuron1":neuron1})
output2 = neuron3.calculate({"neuron1":neuron1})
end = neuron4.calculate({"neuron2":output1,"neuron3":output2})
print(end)