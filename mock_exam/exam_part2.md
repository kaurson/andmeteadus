A small shop wants to predict whether a customer will buy again next month. For each customer, they record four numbers: visits last month, average spend, days since the last visit, and whether they opened the last email (0 or 1).

They train a fully connected feedforward network:

4 input features
one hidden layer with 5 neurons
one output neuron (producing a score between 0 and 1, where higher values indicate a greater likelihood of buying again)
every hidden neuron and the output neuron has a bias
Answer the parts in order. For calculations, show a short breakdown, not only the final number. For written parts, about 1-3 sentences. Start each answer on a new line with the part number.

1. In one or two sentences: what does one row of the shop’s table represent, and what is the network trying to predict?

2. How many weights connect the 4 inputs to the 5 hidden neurons? (Do not count biases)

3. Take one hidden neuron. In this shop example, what two things does it do with its inputs: (a) compute the weighted sum plus bias, and (b) apply a nonlinear activation function? Why is (b) important? What limitation would the network have if every neuron computed only a weighted sum plus bias, without nonlinear activation functions?

4. After many epochs, accuracy on the training customers is almost 100%, but accuracy on a separate test set of customers from the same population is much lower. What problem does this suggest, and what is one change they could try (architecture, training, or data) to improve the situation?