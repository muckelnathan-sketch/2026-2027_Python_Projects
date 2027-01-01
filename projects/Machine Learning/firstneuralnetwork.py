import random
from data import independent as x, dependent as y
import numpy as np
import matplotlib.pyplot as plt
#first time using numpy
#keep noted this model will only be able to train with one output neuron
class neuron:
    def __init__(self,bias,activation_func="tanh"):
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
        elif self.activation_func == "tanh":
            return np.tanh(prediction)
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




def connect(inputer,receiver,weight=None):
    inputer.outputs.append(receiver)
    receiver.inputs.append(inputer)
    if weight == None:
        receiver.weights.append(random.uniform(1,10))
    else:
        receiver.weights.append(weight)

input_layer = []
hidden_layers = []
output_layer = []


def batch_neuron_generation(inputs:int,outputs:int,hidden_layer_amount:int,hidden_layer_activation_func:str, output_layer_activation_func:str,NperHL:list):
    for _ in range(inputs):
        input_layer.append(neuron(0,None))
    for n in range(outputs):
        output_layer.append(neuron(0,output_layer_activation_func))
    for iteration in range(hidden_layer_amount):
        HL = []
        for n in range(NperHL[iteration]):
            
        
            print(n)
            HL.append(neuron(0,hidden_layer_activation_func))
        hidden_layers.append(HL)
def auto_connect():
    for layer_num, layer in enumerate(order):
        try:
            order[layer_num+1]
        except IndexError:
            return 0 #this happens if we are at the output layer
        else:
            for outputting_neuron in layer:
                for receiving_neuron in order[layer_num+1]:
                    outputting_neuron.outputs.append(receiving_neuron)
                    receiving_neuron.inputs.append(outputting_neuron)
                    receiving_neuron.weights.append(random.uniform(-1,1))


batch_neuron_generation(1,1,5,hidden_layer_activation_func="ReLU",output_layer_activation_func=None,NperHL=[8,8,8,8,8])
order = [input_layer,*hidden_layers, output_layer]

auto_connect()


#properties
learning_rate = 0.001
tolerance = 0.001
nudge = 0.01
features = []
def predict(x=None):
    for layer in order:
        for neuron in layer:
            neuron.input_values = []
    for neuron in input_layer:
        if x == None:
            feature = input("Enter the feature: ")
        else:
            feature = x
        features.append(feature)
        for n in neuron.outputs:
            n.input_values.append(feature)
    for hidden_layer in hidden_layers:
        for neuron in hidden_layer:
            z = neuron.evaluate()
            for n in neuron.outputs:
                n.input_values.append(z)
    for i,neuron in enumerate(output_layer):
        z = neuron.evaluate()

    
    
    return z
epoch = 0
previous_loss_function = 0 
while True:
    
    print(f"epoch: {epoch}")
    epoch+=1
    def loss_function():
        residuals = np.array([])
        for i,value in enumerate(x):
            residual = predict(value) - y[i]

            residuals = np.append(residuals,residual)
        errors = np.array(residuals)**2
        mse = np.mean(errors)
        return mse
    updates = []
    for layer in order[::-1]:
        for Neuron in layer:
            neuron_changes = {}
            neuron_changes["ID"] = Neuron
            neuron_changes["new_weights"] = []
            for index in range(len(Neuron.weights)):
                #find the current MSE
                before = loss_function()
                Neuron.weights[index]+=nudge #Nudge the weight
                after = loss_function()
                #find new mse
                Neuron.weights[index]-=nudge#return the weight back
                weight_gradient = (after-before)/nudge #find the gradient
                new_weight = Neuron.weights[index]-(weight_gradient*learning_rate)
                neuron_changes["new_weights"].append(new_weight)
            before = loss_function()
            Neuron.bias += nudge
            after = loss_function()
            Neuron.bias -= nudge
            bias_gradient = (after-before)/nudge
            new_bias = Neuron.bias - (bias_gradient*learning_rate)
            neuron_changes["new_bias"] = new_bias
    #after all neurons gradients are discovered
            updates.append(neuron_changes)
        #UPDATING
    for Neuron in updates:
        for iteration,weight in enumerate(Neuron["new_weights"]):
            Neuron["ID"].weights[iteration] = weight
        Neuron["ID"].bias = Neuron["new_bias"]
    updates = []
    neuron_changes = {}
    


    if epoch%200 == 0:
        print("epoch",epoch,"\nMSE:",loss_function())
        if abs(previous_loss_function - loss_function()) <= tolerance:
            print("ending")
            break
        else:
            previous_loss_function = loss_function()
    if epoch == 100000:
        break

plt.plot(x, [predict(value) for value in x], color="red", linewidth=2, label="Model's Line")
plt.scatter(x,y)
plt.show()