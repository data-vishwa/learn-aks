# Research notes: Neural Networks
Opened 2026-12-28.

| Claim | Number | Source |
|---|---|---|
| Neuron = dot product of inputs and weights, plus bias, through an activation; sigmoid; ReLU | | https://cs231n.github.io/neural-networks-1/ |
| Biological model is very coarse | | https://cs231n.github.io/neural-networks-1/ |
| "Neural" is loose inspiration; the goal is not to model the brain | | https://www.deeplearningbook.org/contents/mlp.html |
| Without the non-linearity, stacked layers collapse into one | | https://cs231n.github.io/neural-networks-1/ |
| A linear model cannot do XOR | | https://www.deeplearningbook.org/contents/mlp.html |
| Universal approximation; layer may be infeasibly large, training may fail to find it | | https://www.deeplearningbook.org/contents/mlp.html |
| Gradient descent, blindfolded hiker, step size, overshooting, mini-batches | | https://cs231n.github.io/optimization-1/ |
| Backpropagation = chain rule applied from the end backward | | https://cs231n.github.io/optimization-2/ |
| Learning rate too high or too low | | https://cs231n.github.io/neural-networks-3/ |
| MNIST: 28 x 28 images, train and test sizes | 60,000 + 10,000 | https://huggingface.co/datasets/ylecun/mnist |
| Test set must be separate; generalization | | https://www.deeplearningbook.org/contents/ml.html |
| Networks can fit random labels | | https://arxiv.org/abs/1611.03530 (abstract) |
| Slightly altered images cause confident errors | | https://arxiv.org/abs/1412.6572 (abstract) |
| Convolutional neurons look at a small region | | https://cs231n.github.io/convolutional-networks/ |

## Measured here with train.py (784-30-10, ReLU, learning rate 0.1, batch 32)
Run: `python3 train.py <folder with the four MNIST .gz files>` (needs numpy).

| Test accuracy | seed 0 (used in lesson) | seed 1 | seed 2 |
|---|---|---|---|
| untrained | 11.9% | 11.1% | 7.3% |
| 3,200 images | 86.6% | 80.7% | 84.4% |
| 1 pass | 93.7% | 94.0% | 93.8% |
| 10 passes | 97.0% | 97.0% | 96.8% |
| 1,000 images, 100 passes (100% on training) | 87.4% | 87.2% | 87.0% |

Seed 0: 298 errors; true 4 read as 9: 26; 5 as 6: 15; 9 as 7: 12; 84 errors above 90% confidence.
1,000 uniform-noise images: 24.6% above 90% confidence; 757 answered "8".
