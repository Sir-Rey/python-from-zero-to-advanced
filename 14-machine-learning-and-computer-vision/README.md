# Stage 14: Machine learning and computer vision

This stage takes you from "what is machine learning?" to training your own U-Net. The examples are small enough to run in seconds, and need no advanced mathematics.

**Before you start:** you know NumPy, pandas, OpenCV and the basics of scikit-learn ([Stage 11](../11-python-libraries/README.md)), and you can write classes ([Stage 07](../07-object-oriented-programming/README.md)).

**Time:** about 20 hours.

**Set up**

- **Colab is recommended.** PyTorch is already installed. For real photos, switch on a free graphics card: **Runtime > Change runtime type > GPU**.
- **VS Code:** run `python -m pip install -r requirements-ml.txt` in the terminal, in an environment for this course.

| # | Lesson | You will be able to |
|---|---|---|
| 1 | [What machine learning is](lessons/01-what-is-machine-learning.md) | Decide whether a problem suits machine learning |
| 2 | [Preparing data](lessons/02-preparing-data.md) | Split data fairly, and avoid leakage |
| 3 | [Evaluating models](lessons/03-evaluating-models.md) | Judge a model by more than accuracy |
| 4 | [Improving models](lessons/04-improving-models.md) | Tune, compare and explain models |
| 5 | [From images to features](lessons/05-images-to-features.md) | Classify images without deep learning |
| 6 | [Neural networks from scratch](lessons/06-neural-networks.md) | Explain how a network learns |
| 7 | [PyTorch: tensors and gradients](lessons/07-pytorch-tensors.md) | Use PyTorch's building blocks |
| 8 | [Datasets and the training loop](lessons/08-training-loop.md) | Train any PyTorch model |
| 9 | [Image classification with CNNs](lessons/09-cnns.md) | Build a network that sees |
| 10 | [Augmentation and transfer learning](lessons/10-transfer-learning.md) | Do more with few photos |
| 11 | [Object detection](lessons/11-object-detection.md) | Find and count objects |
| 12 | [Segmentation and U-Net](lessons/12-segmentation-and-unet.md) | Mark every damaged pixel |

**Want to reach U-Net quickly?** Do lessons 1, 2, 3, 6, 7, 8, 9 and 12. Don't skip lesson 2: it prevents the most common mistake in student projects.

When you finish, take the [Stage 14 assessment](assessment.md), then choose an [advanced project](../15-capstone-projects/README.md). Answers are in the [Stage 14 solutions](../solutions/14-machine-learning-and-computer-vision.md).
