import random
class neuron:
    def __init__(self,bias,activation_func):
        self.weights = []
        self.inputs = []
        self.outputs = []
        self.input_values = []
        self.bias = bias
        self.activation_func = activation_func
        self.prediction = None
    def activation_func_eval(self,prediction):
        if self.activation_func == "ReLU":
            return 0 if prediction <= 0 else prediction
        else:
            return prediction
    def evaluate(self):
        weighted_values = []
        for value,weight in zip(self.input_values,self.weights):
            weighted_values.append(float(value)*float(weight))
        
        prediction = sum(weighted_values) + self.bias
        prediction = self.activation_func_eval(prediction)
        self.prediction =prediction
        return prediction




def connect(inputer,receiver):
    inputer.outputs.append(receiver)
    receiver.inputs.append(inputer)
    receiver.weights.append(random.uniform(1,10))

input_neuron = neuron(1,None)

middle_neuron1 = neuron(1.2,"ReLU")
middle_neuron2 = neuron(3.2,"ReLU")
output_neuron = neuron(3, None)
connect(input_neuron,middle_neuron1)
connect(input_neuron,middle_neuron2)
connect(middle_neuron1,output_neuron)
connect(middle_neuron2,output_neuron)

input_layer = [input_neuron]
hidden_layer = [middle_neuron1,middle_neuron2]
output_layer = [output_neuron]
features = []
for neuron in input_layer:
    feature = input("Enter the feature: ")
    features.append(feature)
    for n in neuron.outputs:
        n.input_values.append(feature)
for neuron in hidden_layer:
    x = neuron.evaluate()
    for n in neuron.outputs:
        n.input_values.append(x)
for i,neuron in enumerate(output_layer):
    x = neuron.evaluate()
    print(f"output neuron {i}:",x)

print("features:",features)
print("\n")
for i,neuron in enumerate(hidden_layer):
    print("hidden layer neuron",i)
    print("input_values:",neuron.input_values)
    print("weights:",neuron.weights)
    print("bias:",neuron.bias)
    print("prediction:",neuron.prediction)
    print("\n")
for i,neuron in enumerate(output_layer):
    print("output neuron",i)
    print("input values: ",neuron.input_values)
    print("weights:", neuron.weights)
    print("bias:",neuron.bias)
    print("\n")

print("final prediction: ", output_neuron.prediction)